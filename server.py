"""Servidor local seguro del panel web de testing (conexion real con las herramientas).

Inicio:
    python server.py                     # solo localhost:8765
    python server.py --generate-token    # token aleatorio impreso en consola (demo segura)
    set TESTING_DASHBOARD_TOKEN=... && python server.py --host 0.0.0.0

Seguridad:
- Por defecto escucha unicamente en 127.0.0.1.
- Si se expone fuera de localhost, exige TESTING_DASHBOARD_TOKEN (>= 12 caracteres).
- POST /api/run solo acepta nombres de suite de una lista blanca y IDs CP-01..CP-08
  validados por expresion regular. Nunca se ejecutan comandos arbitrarios ni shell=True.
- Todas las rutas de archivos se resuelven y se comprueba que permanezcan dentro del proyecto.
"""

from __future__ import annotations

import argparse
import hmac
import json
import mimetypes
import os
import re
import secrets
import subprocess
import sys
import threading
import time
import traceback
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sut import app as sut_app

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
EVIDENCE = ROOT / "evidence"
RUNS = EVIDENCE / "runs"
HISTORY = EVIDENCE / "history.json"
LATEST = EVIDENCE / "latest.json"
CATALOGUE = ROOT / "semana-02-casos-de-prueba" / "casos.json"
DOC_GENERATOR = ROOT / "semana-02-casos-de-prueba" / "generar_documentacion.py"
RUNNERS = ROOT / "runners"

# Unica lista blanca de ejecutores permitidos. Cada entrada es un comando FIJO.
SUITES = {
    "semana2": [sys.executable, str(RUNNERS / "run_semana2.py")],
    "newman": [sys.executable, str(RUNNERS / "run_newman.py")],
    "junit": [sys.executable, str(RUNNERS / "run_junit.py")],
    "selenium": [sys.executable, str(RUNNERS / "run_selenium_maven.py")],
}
ALL_SUITES = ["semana2", "newman", "junit", "selenium"]
VALID_CASE_IDS = [f"CP-{i:02d}" for i in range(1, 9)]
CASE_RE = re.compile(r"^CP-0[1-8]$")
RUN_TIMEOUT = 300
MIN_INTERVAL = 3

TOKEN: str | None = None
STATE_LOCK = threading.Lock()
ACTIVE_RUN_ID: str | None = None
LAST_START = 0.0


def iso_now() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def load_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def safe_path(base: Path, relative: str) -> Path | None:
    """Resuelve una ruta y garantiza que no escape de `base`."""
    try:
        candidate = (base / unquote(relative)).resolve()
        base_resolved = base.resolve()
        if candidate == base_resolved or base_resolved in candidate.parents:
            return candidate
    except Exception:
        return None
    return None


def require_auth(handler: "Handler") -> bool:
    if not TOKEN:
        return True
    recibido = handler.headers.get("X-Dashboard-Token", "")
    return hmac.compare_digest(recibido, TOKEN)


def check_origin(handler: "Handler") -> bool:
    origin = handler.headers.get("Origin")
    if not origin:
        return True
    host = handler.headers.get("Host", "")
    return urlparse(origin).netloc == host


def evidence_files() -> list[dict]:
    items = []
    if not RUNS.exists():
        return items
    for path in sorted(RUNS.rglob("*"), reverse=True):
        if not path.is_file():
            continue
        ext = path.suffix.lower()
        categoria = {
            ".png": "Captura de pantalla",
            ".html": "Reporte HTML",
            ".json": "Resultados JSON",
            ".log": "Registro de ejecución",
            ".xml": "Reporte Surefire / JUnit",
            ".md": "Documento",
        }.get(ext, "Archivo")
        items.append({
            "nombre": path.name,
            "categoria": categoria,
            "run_id": path.relative_to(RUNS).parts[0],
            "ruta": str(path.relative_to(ROOT)).replace("\\", "/"),
            "url": "/evidence/" + str(path.relative_to(EVIDENCE)).replace("\\", "/"),
            "bytes": path.stat().st_size,
            "modificado": datetime.fromtimestamp(path.stat().st_mtime).astimezone().isoformat(timespec="seconds"),
        })
    return items


def latest_case_results() -> dict[str, dict]:
    """Último resultado real por caso, tomado de la ejecución más reciente completa."""
    sources = []
    latest = load_json(LATEST, None)
    if latest:
        sources.append(latest)
    for run in reversed(load_json(HISTORY, [])):
        rid = run.get("id")
        if rid and re.fullmatch(r"[A-Za-z0-9_]+", rid):
            full = load_json(RUNS / rid / "run.json", None)
            if full:
                sources.append(full)
    for source in sources:
        suite = source.get("suites", {}).get("semana2")
        if suite and suite.get("cases"):
            return {c["id"]: c for c in suite["cases"]}
    return {}


SEMANAS = [
    (1, "Socialización del sílabo y repositorio", "Acta de socialización", "Acta de socialización",
     "Socialización del sílabo, creación del repositorio Git y estructura base de carpetas."),
    (2, "Fundamentos y diseño de pruebas automatizadas", "C5.IL1", "Lista de cotejo",
     "QA/QC/Testing, tipos de pruebas, criterio de aceptación y matriz CP-01..CP-08 sobre TecnoShop."),
    (3, "Camino básico y cobertura de código", "C5.IL1", "Rúbrica",
     "Grafo de flujo, complejidad ciclomática V(G)=5 y 5 caminos independientes del Calificador."),
    (4, "Pruebas unitarias con JUnit 5", "C5.IL1", "Rúbrica",
     "Arrange-Act-Assert, anotaciones, aserciones, parámetros límite y reporte JaCoCo."),
    (5, "Diseño de pruebas de integración con Postman", "C5.IL1", "Rúbrica",
     "Códigos HTTP, métodos REST y colección de 8 peticiones: API pública JSONPlaceholder y TecnoShop."),
    (6, "Automatización de API con Newman", "C5.IL1", "Rúbrica",
     "Ejecución por consola de la colección Postman, flujo encadenado y reporte HTML/JSON."),
    (7, "Pruebas funcionales con Selenium IDE", "C5.IL2", "Rúbrica",
     "Diseño del script login-carrito.side con comandos y localizadores sobre TecnoShop."),
    (8, "Selenium WebDriver: entorno y primer script", "C5.IL2", "Lista de cotejo",
     "DriverFactory (Factory), BaseTest, cross browser Chrome/Edge y primera prueba."),
    (9, "Localizadores tradicionales", "C5.IL2", "Rúbrica",
     "id, name, className, tagName, linkText, partialLinkText, CSS y XPath."),
    (10, "Interacciones con elementos del DOM", "C5.IL2", "Rúbrica",
     "Escribir, hacer clic, seleccionar en listas, casillas y Actions (hover)."),
    (11, "Localizadores avanzados", "C5.IL2", "Rúbrica",
     "Localizadores relativos (above, below, toLeftOf, toRightOf, near), XPath y CSS combinados."),
    (12, "Sincronización y esperas", "C5.IL2", "Rúbrica",
     "Espera implícita, explícita y fluida sobre carga dinámica."),
    (13, "Manejo de excepciones", "C5.IL2", "Rúbrica",
     "NoSuchElementException, ElementNotInteractableException, TimeoutException y reintento."),
    (14, "Patrones de diseño: POM y Factory", "C5.IL3", "Rúbrica",
     "Page Object Model (pages/) separado de la lógica de pruebas (tests/)."),
    (15, "Ciclo de vida y TestNG/DataProvider", "C5.IL3", "Rúbrica",
     "Anotaciones, dependencias, grupos, parametrización con @DataProvider y cross browser."),
    (16, "Estrategias de datos y base de datos", "C5.IL3", "Rúbrica",
     "Aislamiento, H2 en memoria, consultas SQL y validación de integridad."),
    (17, "Proyecto final: sustentación", "C5.IL3", "Proyecto final",
     "Flujo completo de compra en TecnoShop, informe final y demostración en vivo."),
]


def semana_catalogo() -> list[dict]:
    return [
        {
            "numero": n, "titulo": t, "indicador": ind, "instrumento": inst,
            "estado": "completada",
            "detalle": det,
            "documento": f"docs/semanas/semana-{n:02d}.md",
            "evidencia": "evidence/ y docs/semanas/",
        }
        for n, t, ind, inst, det in SEMANAS
    ]


def overview() -> dict:
    history = load_json(HISTORY, [])
    catalogue = load_json(CATALOGUE, {})
    total_ejecutados = sum(r.get("total", 0) for r in history)
    total_aprobados = sum(r.get("passed", 0) for r in history)
    total_fallidos = sum(r.get("failed", 0) for r in history)
    ultimo = history[-1] if history else None
    return {
        "proyecto": "Testing y Automatización de Pruebas Funcionales",
        "estudiante": "Dalton Daniel Pinto Zapana",
        "institucion": "I.E.S.T.P. Manuel Núñez Butrón — Juliaca",
        "repositorio": "https://github.com/pintozdalton-creator/testing-automatizacion.git",
        "sistema_bajo_prueba": catalogue.get("sistema_bajo_prueba", {}),
        "criterio_aceptacion": catalogue.get("criterio_aceptacion", {}),
        "semanas": semana_catalogo(),
        "herramientas": [
            {"nombre": "Selenium WebDriver 4 + Chrome/Edge", "uso": "Pruebas funcionales E2E sobre TecnoShop (POM, esperas, excepciones)", "suite": "selenium"},
            {"nombre": "TestNG + DataProvider + H2", "uso": "Ciclo de vida, datos parametrizados e integridad de datos", "suite": "selenium"},
            {"nombre": "Postman + Newman 6", "uso": "Colección API pública JSONPlaceholder + API de TecnoShop", "suite": "newman"},
            {"nombre": "JUnit 5 + Maven + JaCoCo", "uso": "Camino básico, valores límite y cobertura del Calificador", "suite": "junit"},
            {"nombre": "Selenium IDE", "uso": "Diseño de script de interfaz (.side)", "suite": None},
        ],
        "suites_disponibles": list(SUITES.keys()),
        "resumen": {
            "ejecuciones_registradas": len(history),
            "total_pruebas_ejecutadas": total_ejecutados,
            "aprobadas": total_aprobados,
            "fallidas": total_fallidos,
            "porcentaje_exito": round(100 * total_aprobados / total_ejecutados, 1) if total_ejecutados else 0.0,
            "ultima_ejecucion": ultimo,
            "archivos_evidencia": len(evidence_files()),
        },
        "servidor": {
            "hora_actual": iso_now(),
            "autenticacion_requerida": bool(TOKEN),
            "ejecucion_en_curso": ACTIVE_RUN_ID,
        },
    }


def start_run(suites: list[str], case_ids: list[str] | None) -> dict:
    global ACTIVE_RUN_ID, LAST_START
    run_id = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S") + "_" + secrets.token_hex(2)
    with STATE_LOCK:
        if ACTIVE_RUN_ID:
            return {"error": "Ya hay una ejecución en curso", "run_id": ACTIVE_RUN_ID}
        if time.time() - LAST_START < MIN_INTERVAL:
            return {"error": "Espere unos segundos antes de iniciar otra ejecución"}
        ACTIVE_RUN_ID = run_id
        LAST_START = time.time()

    thread = threading.Thread(
        target=execute_run, args=(run_id, suites, case_ids), daemon=True, name=f"run-{run_id}"
    )
    thread.start()
    return {"run_id": run_id, "status": "en_ejecucion", "suites": suites, "case_ids": case_ids or []}


def execute_run(run_id: str, suites: list[str], case_ids: list[str] | None) -> None:
    global ACTIVE_RUN_ID
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    inicio = time.perf_counter()
    started_at = iso_now()
    record = {
        "id": run_id,
        "started_at": started_at,
        "finished_at": None,
        "duration_ms": 0,
        "status": "en_ejecucion",
        "suites": {},
        "total": 0,
        "passed": 0,
        "failed": 0,
        "case_ids": case_ids or [],
    }
    # Publicar inmediatamente el estado "en_ejecucion" para el sondeo del frontend.
    save_json(run_dir / "run.json", record)

    try:
        for suite in suites:
            cmd = list(SUITES[suite])
            if suite == "semana2" and case_ids:
                cmd.extend(["--cases", ",".join(case_ids)])
            cmd.extend(["--run-dir", str(run_dir)])
            proc = subprocess.run(
                cmd, cwd=str(ROOT), capture_output=True, text=True,
                timeout=RUN_TIMEOUT, shell=False,
            )
            (run_dir / f"server.{suite}.stdout.log").write_text(proc.stdout[-200000:], encoding="utf-8")
            (run_dir / f"server.{suite}.stderr.log").write_text(proc.stderr[-200000:], encoding="utf-8")

            payload = None
            for line in proc.stdout.splitlines():
                if line.startswith("RESULT_JSON:"):
                    try:
                        payload = json.loads(line[len("RESULT_JSON:"):])
                    except Exception:
                        pass
                    break
            if payload is None:
                alt = run_dir / "results.json"
                if alt.exists():
                    payload = load_json(alt, None)
            if payload is None:
                payload = {
                    "suite": suite,
                    "tool": "Ejecutor " + suite,
                    "total": 1,
                    "passed": 0,
                    "failed": 1,
                    "cases": [{
                        "id": f"{suite.upper()}-ERR",
                        "nombre": "Fallo del ejecutor",
                        "obtenido": f"El ejecutor termino con codigo {proc.returncode} sin resultados estructurados",
                        "estado": "fallido",
                        "error": (proc.stderr or proc.stdout)[-1500:],
                        "evidencia": "",
                    }],
                }
            save_json(run_dir / f"results-{suite}.json", payload)
            record["suites"][suite] = payload

        for suite_data in record["suites"].values():
            record["total"] += suite_data.get("total", 0)
            record["passed"] += suite_data.get("passed", 0)
            record["failed"] += suite_data.get("failed", 0)
        record["status"] = "con_fallos" if record["failed"] else "completado"
    except Exception as exc:
        record["status"] = "error"
        record["failed"] += 1
        record["total"] += 1
        record["suites"]["error"] = {
            "tool": "Servidor de testing",
            "total": 1, "passed": 0, "failed": 1,
            "cases": [{
                "id": "SERVER-ERR",
                "nombre": "Error de ejecución",
                "obtenido": f"{type(exc).__name__}: {exc}",
                "estado": "fallido",
                "error": traceback.format_exc()[-2000:],
                "evidencia": "",
            }],
        }
    finally:
        record["finished_at"] = iso_now()
        record["duration_ms"] = int((time.perf_counter() - inicio) * 1000)
        save_json(run_dir / "run.json", record)
        history = load_json(HISTORY, [])
        history = [h for h in history if h.get("id") != run_id]
        history.append({k: v for k, v in record.items() if k != "suites"} | {
            "suites": {s: {
                "tool": v.get("tool", s),
                "total": v.get("total", 0),
                "passed": v.get("passed", 0),
                "failed": v.get("failed", 0),
            } for s, v in record["suites"].items()}
        })
        save_json(HISTORY, history[-60:])
        save_json(LATEST, record)
        for generador in (DOC_GENERATOR, ROOT / "docs" / "generar_semanas.py"):
            try:
                subprocess.run([sys.executable, str(generador)], cwd=str(ROOT),
                               capture_output=True, text=True, timeout=30, shell=False)
            except Exception:
                pass
        ACTIVE_RUN_ID = None


class Handler(BaseHTTPRequestHandler):
    server_version = "TestingDashboard/1.0"

    def log_message(self, fmt, *args):
        sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), fmt % args))

    def send_json(self, status: int, data) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def send_file(self, path: Path) -> None:
        if not path.is_file():
            self.send_json(HTTPStatus.NOT_FOUND, {"error": "Archivo no encontrado"})
            return
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        if mime.startswith("text/") or mime in ("application/javascript", "application/json"):
            mime += "; charset=utf-8"
        data = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def send_sut(self, method: str, body: bytes = b"") -> None:
        status, headers, data = sut_app.handle(self, method, self.path, body)
        self.send_response(status)
        if isinstance(headers, dict):
            for k, v in headers.items():
                self.send_header(k, v)
        else:
            self.send_header("Content-Type", headers)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if data:
            self.wfile.write(data)

    def do_GET(self) -> None:
        if self.path.startswith("/sut/") or self.path == "/sut":
            self.send_sut("GET")
            return
        parsed = urlparse(self.path)
        route = parsed.path
        if route == "/api/health":
            self.send_json(HTTPStatus.OK, {"ok": True, "hora": iso_now()})
            return
        if route in ("/", "/index.html", "/styles.css", "/app.js"):
            name = "index.html" if route in ("/", "/index.html") else route.lstrip("/")
            self.send_file(WEB / name)
            return
        if not require_auth(self):
            self.send_json(HTTPStatus.UNAUTHORIZED, {"error": "Token de acceso requerido"})
            return

        if route == "/api/overview":
            self.send_json(HTTPStatus.OK, overview())
        elif route == "/api/cases":
            catalogue = load_json(CATALOGUE, {})
            resultados = latest_case_results()
            casos = []
            for caso in catalogue.get("casos", []):
                res = resultados.get(caso["id"])
                casos.append({
                    **caso,
                    "procedimiento": " -> ".join(caso["pasos"]),
                    "resultado_obtenido": res["obtenido"] if res else None,
                    "estado": res["estado"] if res else "pendiente",
                    "evidencia": res.get("evidencia") if res else None,
                    "error": res.get("error", "") if res else "",
                    "ejecutado_en": res.get("finished_at") if res else None,
                })
            self.send_json(HTTPStatus.OK, {"casos": casos, "criterio_aceptacion": catalogue.get("criterio_aceptacion", {})})
        elif route == "/api/runs":
            self.send_json(HTTPStatus.OK, {"runs": list(reversed(load_json(HISTORY, [])))})
        elif route.startswith("/api/runs/"):
            rid = route[len("/api/runs/"):].strip("/")
            if not re.fullmatch(r"[A-Za-z0-9_]+", rid):
                self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Identificador de ejecución inválido"})
                return
            data = load_json(RUNS / rid / "run.json", None)
            if data is None:
                self.send_json(HTTPStatus.NOT_FOUND, {"error": "Ejecución no encontrada"})
            else:
                self.send_json(HTTPStatus.OK, data)
        elif route == "/api/evidence":
            self.send_json(HTTPStatus.OK, {"evidencias": evidence_files()})
        elif route.startswith("/evidence/"):
            rel = route[len("/evidence/"):]
            target = safe_path(EVIDENCE, rel)
            if target is None or target == EVIDENCE.resolve():
                self.send_json(HTTPStatus.FORBIDDEN, {"error": "Ruta no permitida"})
                return
            self.send_file(target)
        else:
            self.send_json(HTTPStatus.NOT_FOUND, {"error": "Ruta no encontrada"})

    def do_POST(self) -> None:
        if self.path.startswith("/sut/") or self.path == "/sut":
            length = int(self.headers.get("Content-Length", "0"))
            self.send_sut("POST", self.rfile.read(length))
            return
        parsed = urlparse(self.path)
        if parsed.path != "/api/run":
            self.send_json(HTTPStatus.NOT_FOUND, {"error": "Ruta no encontrada"})
            return
        if not check_origin(self):
            self.send_json(HTTPStatus.FORBIDDEN, {"error": "Origen no permitido"})
            return
        if not require_auth(self):
            self.send_json(HTTPStatus.UNAUTHORIZED, {"error": "Token de acceso requerido"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length > 4096:
                self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Cuerpo demasiado grande"})
                return
            body = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": "JSON inválido"})
            return

        suite = body.get("suite", "semana2")
        suites = ALL_SUITES if suite == "all" else [suite]
        if not suites or any(s not in SUITES for s in suites):
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Suite no permitida"})
            return

        case_ids = None
        if body.get("case_ids"):
            raw_ids = body["case_ids"]
            if not isinstance(raw_ids, list) or len(raw_ids) > len(VALID_CASE_IDS):
                self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Lista de casos inválida"})
                return
            case_ids = []
            for cid in raw_ids:
                if not isinstance(cid, str) or not CASE_RE.fullmatch(cid):
                    self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Identificador de caso inválido"})
                    return
                if cid not in case_ids:
                    case_ids.append(cid)
            if not case_ids:
                case_ids = None
        # Los IDs de casos solo se aplican a la suite funcional; si se pide "all",
        # las suites de apoyo (Newman/JUnit) se ejecutan completas.
        if suites != ["semana2"]:
            case_ids = None

        result = start_run(suites, case_ids)
        status = HTTPStatus.CONFLICT if "error" in result else HTTPStatus.ACCEPTED
        self.send_json(status, result)


def main() -> int:
    global TOKEN
    parser = argparse.ArgumentParser(description="Panel web de testing con ejecución real")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--generate-token", action="store_true",
                        help="Genera un token aleatorio de un solo uso para mostrar al profesor")
    args = parser.parse_args()

    token_env = os.environ.get("TESTING_DASHBOARD_TOKEN", "")
    if args.generate_token:
        TOKEN = secrets.token_urlsafe(18)
    elif token_env:
        if len(token_env) < 12:
            print("ERROR: TESTING_DASHBOARD_TOKEN debe tener al menos 12 caracteres", file=sys.stderr)
            return 2
        TOKEN = token_env

    loopback = args.host in ("127.0.0.1", "localhost", "::1")
    if not loopback and not TOKEN:
        print("ERROR: para escuchar fuera de localhost debe configurar TESTING_DASHBOARD_TOKEN "
              "(>= 12 caracteres) o usar --generate-token", file=sys.stderr)
        return 2

    EVIDENCE.mkdir(parents=True, exist_ok=True)
    RUNS.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Panel de testing: http://{args.host}:{args.port}")
    if TOKEN:
        print(f"Token de acceso (solo en esta consola, no se guarda): {TOKEN}")
    else:
        print("Modo local sin token: el acceso queda limitado a este equipo.")
    print("Suites reales disponibles: semana2 (CP-01..08), newman, junit, selenium (TestNG/H2), all")
    print("Pulse Ctrl+C para detener el servidor.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
