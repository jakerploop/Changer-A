"""Ejecutor real de la colección Postman/Newman (semanas 5 y 6) con reporte HTML propio."""

from __future__ import annotations

import html
import json
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLLECTION = ROOT / "postman" / "API-Posts.postman_collection.json"


def iso_now() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def find_newman() -> Path:
    exe = shutil.which("newman")
    if exe:
        return Path(exe)
    appdata = Path.home() / "AppData" / "Roaming" / "npm" / "newman.cmd"
    if appdata.exists():
        return appdata
    raise RuntimeError("Newman no esta instalado (npm install -g newman)")


def write_html_report(payload: dict, out: Path) -> None:
    filas = []
    for c in payload["cases"]:
        filas.append(
            "<tr><td>" + html.escape(c["id"]) + "</td><td>" + html.escape(c["nombre"])
            + "</td><td>" + html.escape(c["obtenido"]) + "</td><td>"
            + html.escape(c["estado"].upper()) + "</td><td>"
            + html.escape(c["error"] or "-") + "</td></tr>"
        )
    doc = (
        "<!doctype html><html lang='es'><head><meta charset='utf-8'>"
        "<title>Reporte Newman - API Posts y TecnoShop</title><style>"
        "body{font-family:system-ui,sans-serif;background:#0f172a;color:#e2e8f0;padding:32px}"
        "h1{color:#38bdf8}table{border-collapse:collapse;width:100%;background:#1e293b}"
        "th,td{border:1px solid #334155;padding:10px;text-align:left}th{background:#334155}"
        ".pass{color:#4ade80;font-weight:700}.fail{color:#f87171;font-weight:700}"
        "</style></head><body><h1>Reporte real de ejecucion Newman / Postman</h1>"
        "<p>Generado: " + html.escape(payload["finished_at"]) + " | Ejecutados: "
        + str(payload["total"]) + " | Aprobados: " + str(payload["passed"])
        + " | Fallidos: " + str(payload["failed"]) + "</p>"
        "<table><tr><th>ID</th><th>Peticion</th><th>Resultado obtenido</th><th>Estado</th><th>Detalle</th></tr>"
        + "".join(filas) + "</table></body></html>"
    )
    out.write_text(doc, encoding="utf-8")


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    args = parser.parse_args()
    run_dir = Path(args.run_dir).resolve()
    run_dir.mkdir(parents=True, exist_ok=True)

    started = iso_now()
    inicio = time.perf_counter()
    newman_json = run_dir / "newman.json"
    cmd = [
        str(find_newman()), "run", str(COLLECTION),
        "-r", "json", "--reporter-json-export", str(newman_json),
    ]
    proc = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, timeout=180)
    (run_dir / "newman.stdout.log").write_text(proc.stdout, encoding="utf-8")
    (run_dir / "newman.stderr.log").write_text(proc.stderr, encoding="utf-8")

    cases = []
    if newman_json.exists():
        data = json.loads(newman_json.read_text(encoding="utf-8"))
        run_data = data.get("run", {})
        # El reportero JSON de Newman lista las aserciones ejecutadas y registra
        # unicamente los fallos en run.failures; una asercion sin fallo esta aprobada.
        failures_por_item: dict[str, list[str]] = {}
        for fallo in run_data.get("failures", []):
            nombre_item = (fallo.get("source") or {}).get("name", "")
            mensaje = (fallo.get("error") or {}).get("message", "Fallo de asercion")
            failures_por_item.setdefault(nombre_item, []).append(mensaje)

        for idx, execution in enumerate(run_data.get("executions", []), start=1):
            assertions = execution.get("assertions", [])
            skipped = [a for a in assertions if a.get("skipped")]
            item_name = execution.get("item", {}).get("name", f"Peticion {idx}")
            errores = failures_por_item.get(item_name, []) + [
                f"{a.get('assertion')}: omitida" for a in skipped
            ]
            response = execution.get("response", {})
            status = response.get("code", "sin respuesta")
            tiempo = response.get("responseTime", 0)
            aprobadas = len(assertions) - len(errores)
            obtenido = (
                f"HTTP {status} en {tiempo} ms | {aprobadas}/{len(assertions)} "
                "aserciones aprobadas"
            )
            error = "; ".join(errores)
            url = execution.get("request", {}).get("url", {})
            url_txt = url.get("raw") or (
                f"{url.get('protocol', 'https')}://{url.get('host', '')}/"
                + "/".join(url.get("path", []))
            )
            cases.append({
                "id": f"API-{idx:02d}",
                "nombre": item_name,
                "descripcion": "Verificacion de integracion HTTP con Postman/Newman",
                "objetivo": "Comprobar codigo HTTP y contrato de la respuesta de la API publica.",
                "procedimiento": execution.get("request", {}).get("method", "GET")
                                 + " " + url_txt,
                "datos": "JSONPlaceholder (sin credenciales)",
                "esperado": "Todas las aserciones de la coleccion en verde",
                "obtenido": obtenido,
                "estado": "aprobado" if not errores and assertions else "fallido",
                "evidencia": "evidence/runs/" + run_dir.name + "/reporte-api.html",
                "error": error,
                "herramienta": "Postman + Newman 6",
                "duracion_ms": int(tiempo or 0),
            })
    else:
        cases.append({
            "id": "API-00",
            "nombre": "Ejecucion de coleccion Newman",
            "descripcion": "Error al generar reporte JSON",
            "objetivo": "Ejecutar la coleccion de API",
            "procedimiento": "newman run API-Posts.postman_collection.json",
            "datos": "-",
            "esperado": "Reporte JSON generado",
            "obtenido": f"Newman finalizo con codigo {proc.returncode} sin reporte JSON",
            "estado": "fallido",
            "evidencia": "",
            "error": proc.stderr.strip()[:1000] or proc.stdout.strip()[-1000:],
            "herramienta": "Postman + Newman 6",
            "duracion_ms": 0,
        })

    passed = sum(1 for c in cases if c["estado"] == "aprobado")
    payload = {
        "suite": "newman",
        "tool": "Postman + Newman 6 (JSONPlaceholder + TecnoShop)",
        "started_at": started,
        "finished_at": iso_now(),
        "duration_ms": int((time.perf_counter() - inicio) * 1000),
        "total": len(cases),
        "passed": passed,
        "failed": len(cases) - passed,
        "cases": cases,
    }
    report_path = run_dir / "reporte-api.html"
    write_html_report(payload, report_path)
    (run_dir / "results.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print("RESULT_JSON:" + json.dumps(payload, ensure_ascii=False))
    return 0 if payload["failed"] == 0 and proc.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
