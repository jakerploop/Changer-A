"""Ejecutor real de la suite Selenium + TestNG + H2 (Maven) sobre TecnoShop.

Uso (siempre invocado por server.py con lista fija de argumentos):
    python runners/run_selenium_maven.py --run-dir <directorio_de_evidencias>
"""

from __future__ import annotations

import argparse
import html
import json
import shutil
import subprocess
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SELENIUM = ROOT / "selenium"


def iso_now() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def write_report(payload: dict, out: Path) -> None:
    filas = "".join(
        "<tr><td>" + html.escape(c["id"]) + "</td><td>" + html.escape(c["nombre"])
        + "</td><td>" + html.escape(c["obtenido"]) + "</td><td>"
        + html.escape(c["estado"].upper()) + "</td></tr>"
        for c in payload["cases"]
    )
    out.write_text(
        "<!doctype html><html lang='es'><head><meta charset='utf-8'>"
        "<title>Reporte Selenium + TestNG - TecnoShop</title><style>"
        "body{font-family:system-ui,sans-serif;background:#0f172a;color:#e2e8f0;padding:32px}"
        "h1{color:#1f8ed8}table{border-collapse:collapse;width:100%;background:#1e293b}"
        "th,td{border:1px solid #334155;padding:10px;text-align:left}th{background:#334155}"
        "</style></head><body><h1>Reporte real Selenium + TestNG (TecnoShop)</h1>"
        "<p>Generado: " + html.escape(payload["finished_at"]) + " | Total: "
        + str(payload["total"]) + " | Aprobados: " + str(payload["passed"])
        + " | Fallidos: " + str(payload["failed"]) + "</p>"
        "<table><tr><th>ID</th><th>Prueba</th><th>Resultado</th><th>Estado</th></tr>"
        + filas + "</table></body></html>",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    args = parser.parse_args()
    run_dir = Path(args.run_dir).resolve()
    run_dir.mkdir(parents=True, exist_ok=True)

    mvn = shutil.which("mvn")
    if not mvn:
        raise RuntimeError("Maven no está instalado o no está en PATH")

    started = iso_now()
    inicio = time.perf_counter()
    cmd = [mvn, "-f", str(SELENIUM / "pom.xml"), "test"]
    proc = subprocess.run(
        cmd, cwd=str(SELENIUM), capture_output=True, text=True, timeout=600, shell=False
    )
    (run_dir / "maven-selenium.stdout.log").write_text(proc.stdout[-300000:], encoding="utf-8")
    (run_dir / "maven-selenium.stderr.log").write_text(proc.stderr[-100000:], encoding="utf-8")

    reports_dir = SELENIUM / "target" / "surefire-reports"
    dest = run_dir / "selenium-surefire-reports"
    dest.mkdir(exist_ok=True)
    cases = []
    idx = 0
    if reports_dir.exists():
        for xml_file in sorted(reports_dir.glob("TEST-*.xml")):
            shutil.copy2(xml_file, dest / xml_file.name)
            tree = ET.parse(xml_file)
            for tc in tree.getroot().findall("testcase"):
                idx += 1
                failure = tc.find("failure")
                if failure is None:
                    failure = tc.find("error")
                skipped = tc.find("skipped")
                nombre = f"{tc.get('classname', '')}.{tc.get('name', '')}"
                if failure is not None:
                    estado = "fallido"
                    obtenido = (failure.get("message") or failure.text or "Fallo TestNG").strip()[:600]
                    error = obtenido
                elif skipped is not None:
                    estado = "fallido"
                    obtenido = "Prueba omitida"
                    error = "Prueba omitida"
                else:
                    estado = "aprobado"
                    obtenido = "Sin fallos: aserciones TestNG/Selenium satisfechas"
                    error = ""
                cases.append({
                    "id": f"E2E-{idx:03d}",
                    "nombre": nombre,
                    "descripcion": "Prueba funcional Selenium + TestNG sobre TecnoShop",
                    "objetivo": tc.get("name", ""),
                    "procedimiento": "mvn -f selenium/pom.xml test (testng.xml)",
                    "datos": "TecnoShop local / H2 en memoria",
                    "esperado": "Prueba en verde",
                    "obtenido": obtenido,
                    "estado": estado,
                    "evidencia": "evidence/runs/" + run_dir.name + "/reporte-selenium.html",
                    "error": error,
                    "herramienta": "Selenium 4 + TestNG + H2",
                    "duracion_ms": int(float(tc.get("time", "0")) * 1000),
                })

    if not cases:
        cases.append({
            "id": "E2E-000",
            "nombre": "Ejecución de suite Selenium/TestNG",
            "descripcion": "Error al generar reportes Surefire",
            "objetivo": "Ejecutar las pruebas funcionales",
            "procedimiento": "mvn -f selenium/pom.xml test",
            "datos": "-",
            "esperado": "Reportes Surefire generados",
            "obtenido": f"Maven terminó con código {proc.returncode} sin reportes",
            "estado": "fallido",
            "evidencia": "",
            "error": (proc.stderr or proc.stdout)[-1500:],
            "herramienta": "Selenium 4 + TestNG + H2",
            "duracion_ms": 0,
        })

    passed = sum(1 for c in cases if c["estado"] == "aprobado")
    payload = {
        "suite": "selenium",
        "tool": "Selenium 4 + TestNG + H2 (Maven)",
        "started_at": started,
        "finished_at": iso_now(),
        "duration_ms": int((time.perf_counter() - inicio) * 1000),
        "total": len(cases),
        "passed": passed,
        "failed": len(cases) - passed,
        "cases": cases,
    }
    write_report(payload, run_dir / "reporte-selenium.html")
    (run_dir / "results.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print("RESULT_JSON:" + json.dumps(payload, ensure_ascii=False))
    return 0 if payload["failed"] == 0 and proc.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
