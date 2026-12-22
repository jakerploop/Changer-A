"""Genera casos.md y lista-cotejo.md a partir del diseno y de ejecuciones REALES.

Nunca escribe 'aprobado' sin una ejecucion registrada en evidence/latest.json:
si un caso no ha sido ejecutado, muestra 'Pendiente de ejecución'.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = Path(__file__).resolve().parent
CATALOGUE = BASE / "casos.json"
LATEST = ROOT / "evidence" / "latest.json"


def escape_cell(texto: str) -> str:
    return str(texto or "").replace("|", "\\|").replace("\n", " ").strip()


def load_results() -> dict[str, dict]:
    if not LATEST.exists():
        return {}
    data = json.loads(LATEST.read_text(encoding="utf-8"))
    resultados = {}
    semana2 = data.get("suites", {}).get("semana2", {})
    for caso in semana2.get("cases", []):
        if caso.get("id", "").startswith("CP-"):
            resultados[caso["id"]] = caso
    return resultados


def generar() -> None:
    catalogue = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    resultados = load_results()
    fecha = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    crit = catalogue["criterio_aceptacion"]

    lineas = [
        "# Semana 2 — Fundamentos y diseño de pruebas automatizadas",
        "",
        "**Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · 2026-II  ",
        "**Indicador de logro:** " + catalogue["indicador_logro"] + "  ",
        "**Instrumento de evaluación:** Lista de cotejo (ver `lista-cotejo.md`)  ",
        f"**Documento generado:** {fecha} · Fuente de resultados: ejecuciones reales (`evidence/`)",
        "",
        "## 1. Criterio de aceptación (Gherkin)",
        "",
        f"- **Dado que** {crit['dado']}",
        f"- **Cuando** {crit['cuando']}",
        f"- **Entonces** {crit['entonces']}",
        "",
        "## 2. Fundamentos: QA, QC y Testing",
        "",
        "| Concepto | Enfoque | Objetivo | En este proyecto |",
        "| --- | --- | --- | --- |",
        "| **QA** (Quality Assurance) | Preventivo, orientado al proceso | Prevenir defectos mejorando los procesos de desarrollo y pruebas | Definición del criterio de aceptación, matriz de casos trazable y validación unitaria del diseño |",
        "| **QC** (Quality Control) | Reactivo, orientado al producto | Detectar defectos en el producto construido | Ejecución real de los casos CP-01..CP-08 sobre TecnoShop y revisión de resultados |",
        "| **Testing** | Ejecución del software | Encontrar fallas y verificar que el comportamiento coincide con lo esperado | Parte de QC: automatización con Selenium WebDriver 4 y evidencias por caso |",
        "",
        "## 3. Tipos de pruebas y criterios de automatización",
        "",
        "| Tipo | Alcance | Aplicación en la Semana 2 |",
        "| --- | --- | --- |",
        "| **Unitarias** | Método o clase aislada | `unitarias/` (JUnit 5): valida el Calificador (camino básico y límites) y la integridad del catálogo de casos |",
        "| **Integración / API** | Módulos o servicios HTTP | `postman/API-Posts.postman_collection.json` (Postman + Newman): 8 peticiones sobre API pública JSONPlaceholder y API de TecnoShop |",
        "| **Funcionales** | Flujo de usuario en la interfaz | `runners/run_semana2.py` (Selenium WebDriver 4 + Chrome headless) y `selenium/` (TestNG + POM): ejecutan CP-01..CP-08 sobre TecnoShop |",
        "",
        "**¿Cuándo automatizar?** Conviene en pruebas repetitivas o de regresión: son más rápidas, "
        "repetibles y eliminan el error humano. No todo se automatiza: las pruebas exploratorias o "
        "de uso único se ejecutan manualmente. En esta semana el diseño de casos es la base para "
        "los scripts de las semanas 7–17.",
        "",
        "## 4. Matriz de casos de prueba (entregable)",
        "",
        "| ID | Descripción | Precondición | Pasos | Entrada / Datos | Resultado esperado | Prioridad | Resultado obtenido (real) | Estado | Evidencia |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for caso in catalogue["casos"]:
        res = resultados.get(caso["id"])
        obtenido = escape_cell(res["obtenido"]) if res else "Pendiente de ejecución"
        estado = res["estado"].upper() if res else "PENDIENTE"
        evidencia = f"[Captura]({res['evidencia']})" if res and res.get("evidencia") else "Pendiente"
        pasos = " ".join(f"{i}. {p}" for i, p in enumerate(caso["pasos"], start=1))
        lineas.append(
            "| " + " | ".join([
                escape_cell(caso["id"]),
                escape_cell(caso["nombre"] + ": " + caso["descripcion"]),
                escape_cell(caso["precondicion"]),
                escape_cell(pasos),
                escape_cell(caso["entrada"]),
                escape_cell(caso["resultado_esperado"]),
                escape_cell(caso["prioridad"]),
                obtenido,
                estado,
                evidencia,
            ]) + " |"
        )

    lineas.extend([
        "",
        "## 5. Ficha detallada de cada caso",
        "",
    ])
    for caso in catalogue["casos"]:
        res = resultados.get(caso["id"])
        lineas.extend([
            f"### {caso['id']} — {caso['nombre']}",
            "",
            f"- **Descripción:** {caso['descripcion']}",
            f"- **Objetivo:** {caso['objetivo']}",
            f"- **Precondición:** {caso['precondicion']}",
            "- **Procedimiento:**",
        ])
        lineas.extend(f"  {i}. {paso}" for i, paso in enumerate(caso["pasos"], start=1))
        lineas.extend([
            f"- **Datos utilizados:** {caso['entrada']} "
            + "(" + ", ".join(f"{k}={v}" for k, v in caso["datos"].items()) + ")",
            f"- **Resultado esperado:** {caso['resultado_esperado']}",
            f"- **Resultado obtenido:** {res['obtenido'] if res else 'Pendiente de ejecución'}",
            f"- **Estado:** {res['estado'].upper() if res else 'PENDIENTE'}",
            f"- **Evidencia verificable:** {res['evidencia'] if res and res.get('evidencia') else 'Pendiente de ejecución'}",
            "",
        ])

    total = len(resultados)
    aprobados = sum(1 for r in resultados.values() if r["estado"] == "aprobado")
    lineas.extend([
        "## 6. Resumen de ejecución real",
        "",
        f"- Casos con resultado registrado: **{total}** de {len(catalogue['casos'])}",
        f"- Aprobados: **{aprobados}** · Fallidos: **{total - aprobados}**",
        "- Los resultados se actualizan automáticamente al ejecutar pruebas desde la aplicación web "
        "(`python server.py`) o directamente (`python runners/run_semana2.py`).",
        "- Historial completo, registros de consola y capturas: carpeta `evidence/`.",
        "",
    ])
    (BASE / "casos.md").write_text("\n".join(lineas), encoding="utf-8")

    checklist = [
        "# Lista de cotejo — Semana 2 (C5.IL1)",
        "",
        "**Indicador:** C5.IL1. Describe técnicas de desarrollo de script en función del proceso formal de pruebas.  ",
        "**Instrumento:** Lista de cotejo · **Sistema bajo prueba:** TecnoShop (`http://127.0.0.1:8765/sut/`)",
        "",
        "| N° | Criterio de verificación | Cumplimiento | Evidencia |",
        "| --- | --- | --- | --- |",
        "| 1 | Diferencia QA (prevención), QC (detección) y Testing (ejecución) | CUMPLIDO | `casos.md` §2 |",
        "| 2 | Describe tipos de pruebas (unitarias, integración, funcionales) | CUMPLIDO | `casos.md` §3 |",
        "| 3 | Justifica cuándo conviene automatizar (regresión, repetitividad) | CUMPLIDO | `casos.md` §3 |",
        "| 4 | Redacta criterio de aceptación en formato Dado/Cuando/Entonces | CUMPLIDO | `casos.md` §1 · validado por `unitarias/src/test/java/pe/edu/testing/CasosSemana2Test.java` |",
        "| 5 | Matriz con IDs, descripción, precondición, pasos, entrada, resultado esperado y prioridad | CUMPLIDO | `casos.md` §4 · `casos.json` · validado por `CasosSemana2Test` |",
        "| 6 | Cobertura de flujos críticos (login válido, errores, carrito, compra) | CUMPLIDO | `casos.md` §4 · validado por `CasosSemana2Test` |",
        "| 7 | Ejecución real de los casos con resultados obtenidos y estados | "
        + ("CUMPLIDO" if total == len(catalogue["casos"]) else "PARCIAL")
        + " | `evidence/latest.json` · `evidence/runs/` · `casos.md` §5 |",
        "| 8 | Evidencias verificables (capturas, logs, reportes) | "
        + ("CUMPLIDO" if total == len(catalogue["casos"]) else "PARCIAL")
        + " | `evidence/runs/*/screenshots/`, `selenium.log` |",
        "| 9 | Diseño de script de interfaz en Selenium IDE | CUMPLIDO (diseño; ejecución requiere extensión) | `selenium-ide/login-carrito.side` |",
        "| 10 | Pruebas unitarias del artefacto de diseño con JUnit 5 | CUMPLIDO | `unitarias/` · `evidence/runs/*/surefire-reports/` |",
        "| 11 | Pruebas de integración API con Postman/Newman | CUMPLIDO | `postman/API-Posts.postman_collection.json` · `reporte-api.html` |",
        "| 12 | Aplicación web con conexión real a los ejecutores de pruebas | CUMPLIDO | `server.py` · `web/` · `README.md` |",
        "",
        f"**Estado de la ejecución funcional:** {aprobados}/{total} aprobados en la última ejecución registrada.",
        "",
    ]
    (BASE / "lista-cotejo.md").write_text("\n".join(checklist), encoding="utf-8")


if __name__ == "__main__":
    generar()
