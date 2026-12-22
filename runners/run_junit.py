"""Ejecutor real de la suite JUnit 5 (Maven) y lector de reportes Surefire/JaCoCo."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNITARIAS = ROOT / "unitarias"


def iso_now() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    args = parser.parse_args()
    run_dir = Path(args.run_dir).resolve()
    run_dir.mkdir(parents=True, exist_ok=True)

    mvn = shutil.which("mvn")
    if not mvn:
        raise RuntimeError("Maven no esta instalado o no esta en PATH")

    started = iso_now()
    inicio = time.perf_counter()
    cmd = [mvn, "-f", str(UNITARIAS / "pom.xml"), "test"]
    proc = subprocess.run(cmd, cwd=str(UNITARIAS), capture_output=True, text=True, timeout=300)
    (run_dir / "maven.stdout.log").write_text(proc.stdout, encoding="utf-8")
    (run_dir / "maven.stderr.log").write_text(proc.stderr, encoding="utf-8")

    reports_dir = UNITARIAS / "target" / "surefire-reports"
    dest = run_dir / "surefire-reports"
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
                    obtenido = (failure.get("message") or failure.text or "Fallo JUnit").strip()[:500]
                    error = obtenido
                elif skipped is not None:
                    estado = "fallido"
                    obtenido = "Prueba omitida (skipped)"
                    error = "Prueba omitida"
                else:
                    estado = "aprobado"
                    obtenido = "Sin fallos: aserciones JUnit 5 satisfechas"
                    error = ""
                cases.append({
                    "id": f"JUNIT-{idx:02d}",
                    "nombre": nombre,
                    "descripcion": "Prueba unitaria JUnit 5 (Calificador y diseno de casos)",
                    "objetivo": tc.get("name", ""),
                    "procedimiento": "mvn -f unitarias/pom.xml test (Arrange-Act-Assert)",
                    "datos": "semana-02-casos-de-prueba/casos.json",
                    "esperado": "Todas las aserciones JUnit 5 sin fallos",
                    "obtenido": obtenido,
                    "estado": estado,
                    "evidencia": "evidence/runs/" + run_dir.name + "/surefire-reports/" + xml_file.name,
                    "error": error,
                    "herramienta": "JUnit 5 + Maven Surefire",
                    "duracion_ms": int(float(tc.get("time", "0")) * 1000),
                })

    jacoco = UNITARIAS / "target" / "site" / "jacoco" / "index.html"
    if jacoco.exists():
        shutil.copytree(jacoco.parent, run_dir / "jacoco", dirs_exist_ok=True)

    if not cases:
        cases.append({
            "id": "JUNIT-00",
            "nombre": "Ejecucion de suite JUnit 5",
            "descripcion": "Error al generar reportes Surefire",
            "objetivo": "Validar el diseno de casos con JUnit 5",
            "procedimiento": "mvn -f unitarias/pom.xml test",
            "datos": "-",
            "esperado": "Reportes Surefire generados",
            "obtenido": f"Maven finalizo con codigo {proc.returncode} sin reportes",
            "estado": "fallido",
            "evidencia": "",
            "error": (proc.stderr or proc.stdout)[-1200:],
            "herramienta": "JUnit 5 + Maven Surefire",
            "duracion_ms": 0,
        })

    passed = sum(1 for c in cases if c["estado"] == "aprobado")
    payload = {
        "suite": "junit",
        "tool": "JUnit 5 + Maven Surefire 3.2.5 + JaCoCo",
        "started_at": started,
        "finished_at": iso_now(),
        "duration_ms": int((time.perf_counter() - inicio) * 1000),
        "total": len(cases),
        "passed": passed,
        "failed": len(cases) - passed,
        "cases": cases,
    }
    (run_dir / "results.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print("RESULT_JSON:" + json.dumps(payload, ensure_ascii=False))
    return 0 if payload["failed"] == 0 and proc.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
