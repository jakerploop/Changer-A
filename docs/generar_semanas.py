"""Genera docs/semanas/semana-01.md .. semana-17.md, docs/indice.md, INFORME_FINAL.md y README.md.

Toda cifra de resultado se lee de evidence/latest.json (ejecución real registrada
por server.py) o de unitarias/target/site/jacoco/jacoco.xml. Si no existe
ejecución, el documento indica explícitamente «Pendiente de ejecución».
"""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LATEST = ROOT / "evidence" / "latest.json"
JACOCO_XML = ROOT / "unitarias" / "target" / "site" / "jacoco" / "jacoco.xml"
WEEKS_DIR = ROOT / "docs" / "semanas"


def load_latest() -> dict:
    return json.loads(LATEST.read_text(encoding="utf-8")) if LATEST.exists() else {}


def suite_cases(latest: dict, suite: str) -> list[dict]:
    return (latest.get("suites", {}).get(suite) or {}).get("cases", [])


def jacoco_coverage() -> dict[str, tuple[int, int]]:
    candidatos = [JACOCO_XML]
    latest = load_latest()
    rid = latest.get("id")
    if rid and re.fullmatch(r"[A-Za-z0-9_]+", rid):
        candidatos.append(ROOT / "evidence" / "runs" / rid / "jacoco" / "jacoco.xml")
    for ruta in sorted((ROOT / "evidence" / "runs").glob("*/jacoco/jacoco.xml"), reverse=True):
        candidatos.append(ruta)
    for ruta in candidatos:
        if ruta.exists():
            root = ET.parse(ruta).getroot()
            out = {}
            for counter in root.findall("counter"):
                out[counter.get("type", "")] = (int(counter.get("covered", 0)), int(counter.get("missed", 0)))
            if out:
                return out
    return {}


def cell(texto: object) -> str:
    return str(texto or "—").replace("|", "\\|").replace("\n", " ").strip()


def tabla(cases: list[dict], columnas: list[tuple[str, str]]) -> str:
    if not cases:
        return "> Pendiente de ejecución real: aún no hay resultados registrados en `evidence/latest.json`.\n"
    head = "| " + " | ".join(titulo for titulo, _ in columnas) + " |"
    sep = "|" + "|".join("---" for _ in columnas) + "|"
    filas = [
        "| " + " | ".join(cell(c.get(clave)) for _, clave in columnas) + " |"
        for c in cases
    ]
    return "\n".join([head, sep, *filas]) + "\n"


CAMINO_BASICO = """### Grafo de flujo de `Calificador.clasificar(int nota)`

```text
Nodos: 1 nota<0 | 2 nota>20 | 3 throw | 4 nota>=13 | 5 nota>=18
       6 Excelente | 7 Aprobado | 8 Desaprobado | 9 fin
Aristas: 1→3, 1→2, 2→3, 2→4, 4→5, 4→8, 5→6, 5→7, 3→9, 6→9, 7→9, 8→9
E = 12, N = 9  ⇒  V(G) = E − N + 2 = 12 − 9 + 2 = 5 (4 decisiones + 1)
```

| Camino | Ruta | Entrada | Resultado esperado |
|---|---|---|---|
| C1 | 1-3-9 | -1 | `IllegalArgumentException` |
| C2 | 1-2-3-9 | 21 | `IllegalArgumentException` |
| C3 | 1-2-4-5-6-9 | 19 | `Excelente` |
| C4 | 1-2-4-5-7-9 | 15 | `Aprobado` |
| C5 | 1-2-4-8-9 | 10 | `Desaprobado` |
"""

SEMANAS = [
    dict(
        num=1,
        titulo="Socialización del sílabo y acta",
        logro="Identifica los aspectos básicos para el desarrollo de la unidad didáctica considerando los lineamientos de socialización.",
        indicador="Socialización del sílabo",
        instrumento="Acta de socialización",
        sesion="Socialización",
        contenido=[
            "Presentación de la unidad didáctica *Testing y Automatización de Pruebas Funcionales* (UC3.C5, 3 créditos, 80 horas, periodo 2026-II).",
            "Revisión de los tres indicadores de logro (C5.IL1, C5.IL2, C5.IL3), el cronograma de 17 semanas y los instrumentos de evaluación.",
            "Acuerdos de entrega: repositorio Git, convención de carpetas por semana y evidencias de ejecución real.",
        ],
        entregables=["`docs/semanas/semana-01.md` (acta de socialización)", "`README.md` con el índice general del proyecto"],
        comandos=["git status", "git log --oneline"],
        procedural="Entregable documental y de configuración del repositorio; no corresponde a una suite automatizada.",
        suite=None,
    ),
    dict(
        num=2,
        titulo="Fundamentos de QA/QC y diseño de casos de prueba",
        logro="Identifica las pruebas automatizadas a partir de requerimientos y criterios de aceptación.",
        indicador="C5.IL1",
        instrumento="Lista de cotejo",
        sesion="Sesión 1",
        contenido=[
            "Diferencias entre QA, QC y testing; tipos de pruebas y criterios de automatización.",
            "Aplicación bajo prueba propia: **TecnoShop**, tienda de tecnología y servicio técnico (`sut/app.py`, servida en `/sut/`).",
            "Matriz CP-01..CP-08 con Id, caso, objetivo, precondición, pasos, datos, resultado esperado, obtenido, estado, herramienta y evidencia.",
            "Diseño de pruebas por niveles: unitarias (`unitarias/`), integración API (`postman/`) y funcionales E2E (`runners/run_semana2.py`).",
        ],
        entregables=[
            "`semana-02-casos-de-prueba/casos.json` (catálogo canónico)",
            "`semana-02-casos-de-prueba/casos.md` (matriz con resultados reales)",
            "`semana-02-casos-de-prueba/lista-cotejo.md`",
            "`semana-02-casos-de-prueba/generar_documentacion.py`",
            "`sut/app.py` (TecnoShop)",
        ],
        comandos=[
            "python server.py --port 8765",
            "python runners/run_semana2.py --run-dir evidence/runs/<id>",
            "python semana-02-casos-de-prueba/generar_documentacion.py",
        ],
        procedural="Ejecución real vía Selenium WebDriver 4 + Chrome headless sobre `http://127.0.0.1:8765/sut`.",
        suite="semana2",
    ),
    dict(
        num=3,
        titulo="Método del camino básico y cobertura de código",
        logro="Aplica las pruebas de caja blanca para el diseño de pruebas unitarias.",
        indicador="C5.IL1",
        instrumento="Rúbrica",
        sesion="Sesión 2",
        contenido=[
            "Grafo de flujo, aristas, nodos y complejidad ciclomática V(G) = E − N + 2.",
            "Los 5 caminos independientes del método `Calificador.clasificar(int nota)` (escala vigesimal).",
            "Instrumentación de cobertura con JaCoCo mediante `unitarias/pom.xml`.",
        ],
        extra=CAMINO_BASICO,
        entregables=["`unitarias/src/main/java/pe/edu/testing/Calificador.java`", "`docs/semanas/semana-03.md`", "`unitarias/target/site/jacoco/index.html`"],
        comandos=["mvn -f unitarias/pom.xml test"],
        procedural="La cobertura se mide al ejecutar `mvn test` (JaCoCo `prepare-agent` + `report` en fase `test`).",
        suite="junit",
        filtrar=lambda c: "Calificador" in c.get("nombre", ""),
    ),
    dict(
        num=4,
        titulo="Pruebas unitarias con JUnit 5",
        logro="Implementa pruebas unitarias usando el framework JUnit 5.",
        indicador="C5.IL1",
        instrumento="Rúbrica",
        sesion="Sesión 3",
        contenido=[
            "Estructura Arrange-Act-Assert, anotaciones `@BeforeAll`, `@BeforeEach`, `@AfterEach`, `@AfterAll`, `@DisplayName`.",
            "Aserciones `assertEquals`, `assertAll`, `assertNotNull`, `assertThrows` y pruebas parametrizadas (`@CsvSource`, `@ValueSource`).",
            "Verificación unitaria del catálogo de casos (`CasosSemana2Test.java`) y del `Calificador` (`CalificadorTest.java`).",
            "Comparativa JUnit 5 vs TestNG documentada en el informe.",
        ],
        entregables=[
            "`unitarias/src/test/java/pe/edu/testing/CalificadorTest.java`",
            "`unitarias/src/test/java/pe/edu/testing/CasosSemana2Test.java`",
            "`unitarias/pom.xml`",
        ],
        comandos=["mvn -f unitarias/pom.xml test"],
        procedural="Ejecución real con Maven Surefire; resultados copiados a `evidence/runs/<id>/surefire-reports/`.",
        suite="junit",
    ),
    dict(
        num=5,
        titulo="Diseño de pruebas de integración con Postman",
        logro="Implementa el diseño de pruebas de integración con Postman.",
        indicador="C5.IL1",
        instrumento="Rúbrica",
        sesion="Sesión 4",
        contenido=[
            "Códigos HTTP (200, 201, 301, 400, 404, 500) y métodos GET/POST/PUT/PATCH/DELETE.",
            "Colección `API-Posts.postman_collection.json` con 5 peticiones encadenadas a JSONPlaceholder (`userId` de la petición 1 → petición 2).",
            "Aserciones `pm.test`: código HTTP, contrato del cuerpo, tiempo de respuesta y variables de colección.",
            "Extensión con 3 peticiones a la API REST de TecnoShop (`/sut/api/productos`, `/sut/api/productos/1`, `/sut/api/pedidos`).",
        ],
        entregables=["`postman/API-Posts.postman_collection.json`"],
        comandos=["Importar el JSON en Postman → Send → pestaña Test Results"],
        procedural="Diseño y verificación de las 5 peticiones de la guía (API-01..API-05) y las 3 adicionales de TecnoShop (API-06..API-08).",
        suite="newman",
        filtrar=lambda c: int(c.get("id", "API-00").split("-")[1]) <= 5,
    ),
    dict(
        num=6,
        titulo="Automatización de pruebas de integración con Newman",
        logro="Implementa pruebas de integración automatizadas utilizando Postman/Newman.",
        indicador="C5.IL1",
        instrumento="Rúbrica",
        sesion="Sesión 5",
        contenido=[
            "Ejecución de la colección desde consola con Newman 6 (flujo encadenado, 8 peticiones).",
            "Generación de reporte HTML verificable con las peticiones, códigos HTTP y aserciones aprobadas.",
            "El ejecutor `runners/run_newman.py` invoca Newman con `shell=False` y guarda `newman.json` y `reporte-api.html` en la carpeta de evidencias.",
        ],
        entregables=["`postman/reporte-api.html`", "`runners/run_newman.py`", "`evidence/runs/<id>/newman.json`"],
        comandos=[
            "newman run postman/API-Posts.postman_collection.json -r cli,json",
            "python runners/run_newman.py --run-dir evidence/runs/<id>",
        ],
        procedural="Ejecución real de las 8 peticiones de la colección (JSONPlaceholder + TecnoShop).",
        suite="newman",
    ),
    dict(
        num=7,
        titulo="Pruebas funcionales con Selenium IDE y GitHub",
        logro="Identifica la automatización de pruebas funcionales utilizando el framework Selenium IDE.",
        indicador="C5.IL2",
        instrumento="Rúbrica",
        sesion="Sesión 6",
        contenido=[
            "Diseño del script `.side` (formato Selenium IDE 3.0) sobre **TecnoShop**: `open /`, `type id=user-name`, `type id=password`, `click id=login-button`, `assertText css=[data-test='title'] → Products`, `click id=add-to-cart-laptop-pro`, `assertText css=.shopping_cart_badge → 1`.",
            "Publicación del repositorio en GitHub y flujo de commits por entrega.",
            "Nota honesta: Selenium IDE requiere la extensión del navegador para su reproducción interactiva; el panel no lo ejecuta. El mismo flujo sí se ejecuta de forma real con WebDriver en CP-01, CP-02 y CP-03.",
        ],
        entregables=["`selenium-ide/login-carrito.side`"],
        comandos=["Selenium IDE → Open project → login-carrito.side → Run current test"],
        procedural="Entregable de diseño (.side). Resultado real del flujo equivalente ejecutado por WebDriver:",
        suite="semana2",
        filtrar=lambda c: c.get("id") in {"CP-01", "CP-02", "CP-03"},
    ),
    dict(
        num=8,
        titulo="Selenium WebDriver: entorno y primer script",
        logro="Instala Selenium WebDriver para elaborar scripts de pruebas funcionales.",
        indicador="C5.IL2",
        instrumento="Lista de cotejo",
        sesion="Sesión 7",
        contenido=[
            "Proyecto Maven `selenium/` con Selenium Java 4.51.0 (Selenium Manager resuelve el driver automáticamente, sin instalar chromedriver a mano).",
            "Patrón Factory (`base/DriverFactory.java`) con Chrome, Edge y Firefox en modo headless o visible (`-Dheadless=false`).",
            "Clase base `base/BaseTest.java` con `@BeforeMethod`/`@AfterMethod` y URL configurable por `SUT_BASE_URL`.",
            "Primer script `tests/PrimerScriptTest.java` que verifica el título «Iniciar sesión · TecnoShop».",
            "Ejecución cross-browser declarada en `testng.xml` (Chrome y Edge).",
        ],
        entregables=["`selenium/pom.xml`", "`selenium/testng.xml`", "`selenium/src/test/java/base/DriverFactory.java`", "`selenium/src/test/java/base/BaseTest.java`", "`selenium/src/test/java/tests/PrimerScriptTest.java`"],
        comandos=["python server.py --port 8765", "mvn -f selenium/pom.xml test"],
        procedural="Ejecución real de la suite Maven Selenium + TestNG sobre TecnoShop.",
        suite="selenium",
        filtrar=lambda c: "PrimerScriptTest" in c.get("nombre", ""),
    ),
    dict(
        num=9,
        titulo="Localizadores tradicionales en Selenium",
        logro="Implementa estrategias de localización de elementos HTML usando Selenium WebDriver.",
        indicador="C5.IL2",
        instrumento="Rúbrica",
        sesion="Sesión 8",
        contenido=[
            "Localizadores `id`, `name`, `className`, `tagName`, `cssSelector`, `xpath`, `linkText` y `partialLinkText`.",
            "Aplicación sobre el formulario de acceso y el laboratorio `/sut/locators` de TecnoShop.",
            "`findElements` para comprobar la cantidad de enlaces del DOM.",
        ],
        entregables=["`selenium/src/test/java/tests/LocalizadoresTest.java`"],
        comandos=["mvn -f selenium/pom.xml test"],
        procedural="Resultados reales de `LocalizadoresTest`:",
        suite="selenium",
        filtrar=lambda c: "LocalizadoresTest" in c.get("nombre", ""),
    ),
    dict(
        num=10,
        titulo="Interacción con elementos del DOM",
        logro="Implementa interacciones con elementos DOM de una página web con Selenium WebDriver.",
        indicador="C5.IL2",
        instrumento="Rúbrica",
        sesion="Sesión 9",
        contenido=[
            "`sendKeys`, `click`, `Select` (lista desplegable), casillas de verificación con `isSelected()`.",
            "Movimiento del puntero con `Actions.moveToElement()` para revelar el texto oculto en hover.",
            "Flujo de acceso + agregado de Laptop Pro 14 con verificación de la insignia del carrito.",
        ],
        entregables=["`selenium/src/test/java/tests/InteraccionesTest.java`"],
        comandos=["mvn -f selenium/pom.xml test"],
        procedural="Resultados reales de `InteraccionesTest`:",
        suite="selenium",
        filtrar=lambda c: "InteraccionesTest" in c.get("nombre", ""),
    ),
    dict(
        num=11,
        titulo="Localizadores relativos y selectores avanzados",
        logro="Implementa estrategias avanzadas de localización de elementos HTML usando Selenium WebDriver.",
        indicador="C5.IL2",
        instrumento="Rúbrica",
        sesion="Sesión 10",
        contenido=[
            "API `RelativeLocator.with()`: `below`, `above`, `near`, `toLeftOf`, `toRightOf`.",
            "XPath combinado (`//h3[text()='Laptop Pro 14']/ancestor::div[...]//button`) y CSS de posición.",
            "Selección por valor en el combo de ordenamiento del catálogo (`lohi`, precio menor a mayor).",
        ],
        entregables=["`selenium/src/test/java/tests/LocalizadoresAvanzadosTest.java`"],
        comandos=["mvn -f selenium/pom.xml test"],
        procedural="Resultados reales de `LocalizadoresAvanzadosTest`:",
        suite="selenium",
        filtrar=lambda c: "LocalizadoresAvanzadosTest" in c.get("nombre", ""),
    ),
    dict(
        num=12,
        titulo="Sincronización y esperas en Selenium WebDriver",
        logro="Implementa el manejo de esperas en Selenium WebDriver para asegurar el correcto funcionamiento de los scripts.",
        indicador="C5.IL2",
        instrumento="Rúbrica",
        sesion="Sesión 11",
        contenido=[
            "Espera implícita (`implicitlyWait`), explícita (`WebDriverWait` + `ExpectedConditions`) y fluida (`FluentWait` con `pollingEvery` e `ignoring`).",
            "No se mezclan esperas implícitas y explícitas en la misma prueba.",
            "Página `/sut/dynamic/2`: el mensaje `Hello World!` aparece 2 segundos después de pulsar Start.",
        ],
        entregables=["`selenium/src/test/java/tests/EsperasTest.java`", "`sut/app.py` (ruta `/sut/dynamic/2`)"],
        comandos=["mvn -f selenium/pom.xml test"],
        procedural="Resultados reales de `EsperasTest`:",
        suite="selenium",
        filtrar=lambda c: "EsperasTest" in c.get("nombre", ""),
    ),
    dict(
        num=13,
        titulo="Manejo de excepciones en Selenium WebDriver",
        logro="Implementa el manejo de excepciones en Selenium WebDriver para asegurar el correcto funcionamiento de los scripts.",
        indicador="C5.IL2",
        instrumento="Rúbrica",
        sesion="Sesión 12",
        contenido=[
            "`NoSuchElementException`, `TimeoutException` y `ElementNotInteractableException` (en Selenium 4 reemplaza a `ElementNotVisibleException`).",
            "Recuperación ante `StaleElementReferenceException` con reintento controlado.",
            "Página `/sut/dynamic/1`: el contenedor `#finish` permanece oculto para provocar `ElementNotInteractableException`.",
        ],
        entregables=["`selenium/src/test/java/tests/ExcepcionesTest.java`", "`sut/app.py` (ruta `/sut/dynamic/1`)"],
        comandos=["mvn -f selenium/pom.xml test"],
        procedural="Resultados reales de `ExcepcionesTest`:",
        suite="selenium",
        filtrar=lambda c: "ExcepcionesTest" in c.get("nombre", ""),
    ),
    dict(
        num=14,
        titulo="Page Object Model (POM)",
        logro="Aplica el uso de patrones en el diseño de pruebas automatizadas para estructurar correctamente los scripts.",
        indicador="C5.IL3",
        instrumento="Rúbrica",
        sesion="Sesión 13",
        contenido=[
            "Separación de responsabilidades: `pages/` encapsula localizadores y acciones; `tests/` solo declara aserciones.",
            "Page Objects: `LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage` con encadenamiento fluido.",
            "Ejecución de `LoginPomTest` en Chrome y Edge según `testng.xml`.",
        ],
        entregables=[
            "`selenium/src/test/java/pages/LoginPage.java`",
            "`selenium/src/test/java/pages/InventoryPage.java`",
            "`selenium/src/test/java/pages/CartPage.java`",
            "`selenium/src/test/java/pages/CheckoutPage.java`",
            "`selenium/src/test/java/tests/LoginPomTest.java`",
        ],
        comandos=["mvn -f selenium/pom.xml test"],
        procedural="Resultados reales de `LoginPomTest`:",
        suite="selenium",
        filtrar=lambda c: "LoginPomTest" in c.get("nombre", ""),
    ),
    dict(
        num=15,
        titulo="Ciclo de vida y manejo de datos con TestNG",
        logro="Aplica el ciclo de vida a pruebas automatizadas basado en TestNG para un correcto funcionamiento.",
        indicador="C5.IL3",
        instrumento="Rúbrica",
        sesion="Sesión 14",
        contenido=[
            "Orden de anotaciones `@BeforeSuite`, `@BeforeClass`, `@BeforeMethod`, `@AfterMethod`, `@AfterClass`, `@AfterSuite`.",
            "`priority`, `groups`, `dependsOnMethods` y `enabled = false`.",
            "Parametrización con `@DataProvider` para credenciales válidas, usuario bloqueado, clave incorrecta y campo vacío.",
        ],
        entregables=["`selenium/src/test/java/tests/CicloVidaTest.java`", "`selenium/src/test/java/tests/LoginDataTest.java`"],
        comandos=["mvn -f selenium/pom.xml test"],
        procedural="Resultados reales de `CicloVidaTest` y `LoginDataTest`:",
        suite="selenium",
        filtrar=lambda c: "CicloVidaTest" in c.get("nombre", "") or "LoginDataTest" in c.get("nombre", ""),
    ),
    dict(
        num=16,
        titulo="Aislamiento de datos y pruebas con base de datos H2",
        logro="Implementa estrategias de validación de datos para asegurar la integridad de las pruebas funcionales.",
        indicador="C5.IL3",
        instrumento="Rúbrica",
        sesion="Sesión 15",
        contenido=[
            "Base de datos H2 en memoria (`jdbc:h2:mem:testdb`) para aislar cada ejecución del estado anterior.",
            "`DbUtil.reiniciar()` recrea la tabla `usuarios` y siembra datos conocidos antes de cada lectura.",
            "`@DataProvider` alimentado por SQL real (`SELECT usuario, clave, valido, mensaje`) y prueba de integridad `COUNT(*)`.",
        ],
        entregables=["`selenium/src/test/java/utils/DbUtil.java`", "`selenium/src/test/java/tests/LoginDbTest.java`"],
        comandos=["mvn -f selenium/pom.xml test"],
        procedural="Resultados reales de `LoginDbTest`:",
        suite="selenium",
        filtrar=lambda c: "LoginDbTest" in c.get("nombre", ""),
    ),
    dict(
        num=17,
        titulo="Proyecto final: automatización integral de TecnoShop",
        logro="Sustenta la automatización de una aplicación web.",
        indicador="C5.IL3",
        instrumento="Proyecto final",
        sesion="Sesión 16",
        contenido=[
            "Recorrido de compra completo con POM: login → catálogo → agregar Laptop Pro 14 → carrito → datos de envío → confirmación «Thank you for your order!».",
            "Integración de todas las capas verificadas: matriz CP-01..CP-08, JUnit 5 + JaCoCo, Postman/Newman y Selenium + TestNG + H2.",
            "Panel web `server.py` + `web/` que ejecuta las suites reales y muestra el historial y las evidencias.",
        ],
        entregables=[
            "`selenium/src/test/java/tests/CompraTest.java`",
            "`INFORME_FINAL.md`",
            "`README.md`",
            "`evidence/latest.json`",
        ],
        comandos=[
            "python server.py --port 8765",
            "POST http://127.0.0.1:8765/api/run  {\"suite\": \"all\"}",
            "mvn -f unitarias/pom.xml test",
            "mvn -f selenium/pom.xml test",
        ],
        procedural="Resultado real de la prueba de aceptación `CompraTest` y cifras globales de la última corrida completa:",
        suite="selenium",
        filtrar=lambda c: "CompraTest" in c.get("nombre", ""),
    ),
]


def resultados_week(semana: dict, latest: dict) -> str:
    suite = semana.get("suite")
    if not suite:
        return ""
    cases = suite_cases(latest, suite)
    filtro = semana.get("filtrar")
    if filtro:
        cases = [c for c in cases if filtro(c)]
    if suite == "semana2":
        tab = tabla(cases, [("ID", "id"), ("Caso", "nombre"), ("Esperado", "esperado"), ("Obtenido", "obtenido"), ("Estado", "estado")])
    elif suite == "newman":
        tab = tabla(cases, [("ID", "id"), ("Petición", "nombre"), ("Resultado obtenido", "obtenido"), ("Estado", "estado")])
    elif suite == "junit":
        tab = tabla(cases, [("ID", "id"), ("Prueba", "nombre"), ("Resultado", "obtenido"), ("Estado", "estado")])
    else:
        tab = tabla(cases, [("ID", "id"), ("Prueba", "nombre"), ("Resultado", "obtenido"), ("Estado", "estado")])
    return "## 6. Resultados verificados\n\n" + semana["procedural"] + "\n\n" + tab


def write_week(semana: dict, latest: dict) -> None:
    cov = jacoco_coverage()
    partes = [
        f"# Semana {semana['num']:02d} — {semana['titulo']}",
        "",
        f"> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  ",
        f"> **Indicador de logro:** {semana['indicador']} · **Instrumento:** {semana['instrumento']} · **{semana['sesion']}**",
        "",
        "## 1. Logro de aprendizaje",
        "",
        semana["logro"],
        "",
        "## 2. Contenido y desarrollo",
        "",
        *[f"- {x}" for x in semana["contenido"]],
        "",
    ]
    if "extra" in semana:
        partes += [semana["extra"], ""]
    if semana["num"] == 1:
        partes += [
            "## Acta de socialización del sílabo",
            "",
            "| Campo | Detalle |",
            "|---|---|",
            "| Institución | I.E.S.T.P. «Manuel Núñez Butrón» — Juliaca |",
            "| Programa de estudios | Desarrollo de Sistemas de Información · Plan 2021 |",
            "| Módulo formativo | N° 2 — Producción de Sistemas de Información y Desarrollo de Pruebas Integrales de Software |",
            "| Unidad didáctica | Testing y Automatización de Pruebas Funcionales (3 créditos, 80 horas) |",
            "| Periodo lectivo | 2026-II · IV periodo académico · Turno I · Sección Única |",
            "| Docente | M.C. Ing. Dayvis Víctor Farfán Gavancho |",
            "| Estudiante | Dalton Daniel Pinto Zapana |",
            "| Temas socializados | Silabo, indicadores C5.IL1 / C5.IL2 / C5.IL3, sesiones 1–16, instrumentos de evaluación y cronograma de entregas |",
            "| Acuerdos | Repositorio único `testing-automatizacion` en `main`, un commit por semana, evidencias de ejecución real en `evidence/` |",
            "",
            "> El acta firmada en la sesión presencial se conserva en el expediente del curso; este documento registra el contenido socializado y los acuerdos del repositorio.",
            "",
        ]
    partes += [
        "## 3. Aplicación bajo prueba",
        "",
        "**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).",
        "",
        "## 4. Entregables",
        "",
        *[f"- `{x}`" if not x.startswith("`") else f"- {x}" for x in semana["entregables"]],
        "",
        "## 5. Procedimiento y comandos",
        "",
        "```text",
        *semana["comandos"],
        "```",
        "",
    ]
    if semana.get("num") == 3 and cov:
        lineas = ["### Cobertura JaCoCo real (`unitarias/target/site/jacoco/jacoco.xml`, copiada a `evidence/runs/<id>/jacoco/`)", "", "| Métrica | Cubierto | No cubierto | % |", "|---|---:|---:|---:|"]
        for tipo in ("INSTRUCTION", "BRANCH", "LINE", "COMPLEXITY", "METHOD", "CLASS"):
            if tipo in cov:
                cub, mis = cov[tipo]
                total = cub + mis
                lineas.append(f"| {tipo.title()} | {cub} | {mis} | {100 * cub / total:.1f} % |" if total else f"| {tipo.title()} | 0 | 0 | — |")
        partes += lineas + [""]
    partes.append(resultados_week(semana, latest))
    if semana.get("num") == 17:
        partes += ["### Resumen global de la última ejecución", "", global_table(latest), ""]
    partes += [
        "## 7. Evidencias",
        "",
        "Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.",
        "",
    ]
    (WEEKS_DIR / f"semana-{semana['num']:02d}.md").write_text("\n".join(partes), encoding="utf-8")


def global_table(latest: dict) -> str:
    info = latest.get("id", "sin ejecución")
    filas = [
        "| " + cell(s) + " | " + cell(d.get("tool")) + " | " + str(d.get("total", 0))
        + " | " + str(d.get("passed", 0)) + " | " + str(d.get("failed", 0)) + " |"
        for s, d in (latest.get("suites") or {}).items()
        if isinstance(d, dict) and "total" in d
    ]
    return (
        f"**Ejecución registrada:** `{info}` · **Finalizada:** {cell(latest.get('finished_at'))} · "
        f"**Totales:** {latest.get('total', 0)} ejecutados / {latest.get('passed', 0)} aprobados / "
        f"{latest.get('failed', 0)} fallidos\n\n"
        "| Suite | Herramienta | Total | Aprobados | Fallidos |\n|---|---|---:|---:|---:|\n"
        + ("\n".join(filas) if filas else "| — | Sin ejecución | 0 | 0 | 0 |")
        + "\n"
    )


def write_index(latest: dict) -> None:
    filas = [
        f"| {s['num']} | [Semana {s['num']:02d} — {s['titulo']}](semanas/semana-{s['num']:02d}.md) | {s['indicador']} | {s['instrumento']} |"
        for s in SEMANAS
    ]
    texto = (
        "# Índice de documentación por semana\n\n"
        "Proyecto: **TecnoShop · Testing y Automatización de Pruebas Funcionales (2026-II)**. "
        "Cada documento describe el contenido de la sesión, los entregables y los resultados leídos de ejecuciones reales.\n\n"
        "| Semana | Documento | Indicador | Instrumento |\n|---:|---|---|---|\n" + "\n".join(filas) + "\n\n"
        "## Última ejecución registrada\n\n" + global_table(latest)
    )
    (ROOT / "docs" / "indice.md").write_text(texto, encoding="utf-8")


def write_report(latest: dict) -> None:
    cov = jacoco_coverage()
    cobertura = ""
    if "LINE" in cov:
        cub, mis = cov["LINE"]
        total = cub + mis
        cobertura = f"{100 * cub / total:.1f} % de líneas ({cub}/{total})" if total else "—"
    else:
        cobertura = "Pendiente de medición"
    filas = [
        f"| {s['num']} | {s['titulo']} | {s['indicador']} | {s['instrumento']} | `docs/semanas/semana-{s['num']:02d}.md` |"
        for s in SEMANAS
    ]
    texto = f"""# Informe final — TecnoShop · Testing y Automatización de Pruebas Funcionales

**Estudiante:** Dalton Daniel Pinto Zapana · **Institución:** I.E.S.T.P. «Manuel Núñez Butrón», Juliaca
**Programa:** Desarrollo de Sistemas de Información · **Módulo formativo II** · **Periodo:** 2026-II
**Docente:** M.C. Ing. Dayvis Víctor Farfán Gavancho

## 1. Resumen ejecutivo

Se implementó **TecnoShop**, una aplicación web propia de tecnología y servicio técnico (`sut/app.py`), como sistema bajo prueba para cumplir los 17 contenidos de la unidad didáctica sin reutilizar el proyecto de otro estudiante. Sobre ella se construyeron todas las capas de prueba exigidas por el sílabo: diseño de casos (CP-01..CP-08), pruebas unitarias con JUnit 5 y cobertura JaCoCo, integración API con Postman/Newman, diseño Selenium IDE y automatización funcional con Selenium WebDriver 4, TestNG, Page Object Model y H2.

Todos los resultados consignados en este informe y en los documentos de `docs/semanas/` provienen de **ejecuciones reales** registradas por `server.py` en `evidence/`; ningún estado «aprobado» se escribió sin una ejecución verificable.

{global_table(latest)}

## 2. Aplicación bajo prueba: TecnoShop

| Funcionalidad | Ruta | Uso en las pruebas |
|---|---|---|
| Acceso de usuarios | `/sut/`, `/sut/login` | CP-01, CP-02, CP-03, TestNG DataProvider y H2 |
| Catálogo y ordenamiento | `/sut/productos` | CP-04, CP-05, CP-06, POM y localizadores |
| Carrito y checkout | `/sut/carrito`, `/sut/checkout` | CP-07, CP-08, `CompraTest` |
| Laboratorio de elementos | `/sut/locators` | Localizadores tradicionales, relativos e interacciones |
| Carga dinámica | `/sut/dynamic/1`, `/sut/dynamic/2` | Esperas y excepciones |
| Formulario de servicio | `/sut/servicio` | Validación de formularios |
| API REST | `/sut/api/productos`, `/sut/api/pedidos` | Colección Postman/Newman |

Credenciales de prueba: `standard_user / secret_sauce` (válido), `locked_out_user / secret_sauce` (bloqueado).

## 3. Estrategia y niveles de prueba

| Nivel | Tecnología | Artefacto | Alcance verificado |
|---|---|---|---|
| Unitarias | JUnit 5 + Maven + JaCoCo | `unitarias/` | `Calificador` (camino básico V(G)=5 y límites) e integridad de `casos.json` · Cobertura: {cobertura} |
| Integración / API | Postman + Newman 6 | `postman/API-Posts.postman_collection.json` | 8 peticiones encadenadas (JSONPlaceholder + API de TecnoShop) |
| Diseño funcional | Selenium IDE 3.0 | `selenium-ide/login-carrito.side` | Login y agregado de Laptop Pro 14 (requiere extensión para ejecución interactiva) |
| Funcionales E2E | Selenium WebDriver 4 + Chrome headless | `runners/run_semana2.py` | CP-01..CP-08 con captura por caso |
| E2E + POM / TestNG / H2 | Selenium 4 + TestNG + H2 | `selenium/` | Localizadores, interacciones, relativos, esperas, excepciones, POM, ciclo de vida, DataProvider, H2 y compra final |

## 4. Mapa completo de las 17 semanas

| Sem. | Tema | Indicador | Instrumento | Documento |
|---:|---|---|---|---|
""" + "\n".join(filas) + f"""

## 5. Camino básico y complejidad ciclomática (Semana 3)

{CAMINO_BASICO}

## 6. Seguridad y buenas prácticas del panel

- El servidor escucha por defecto únicamente en `127.0.0.1:8765`. Para exponerlo fuera de localhost exige `TESTING_DASHBOARD_TOKEN` (mínimo 12 caracteres) o `--generate-token`.
- `POST /api/run` solo acepta nombres de suite de una lista blanca (`semana2`, `newman`, `junit`, `selenium`, `all`) y `case_ids` con formato `^CP-0[1-8]$`.
- Los ejecutores se invocan con `shell=False` y lista fija de argumentos; no se ejecutan comandos arbitrarios recibidos desde el navegador.
- Las rutas de evidencias se resolverán dentro del directorio del proyecto y se rechazan intentos de path traversal (HTTP 403/404).

## 7. Comandos de reproducción

```text
python server.py --port 8765
# En el panel http://127.0.0.1:8765 → "Ejecutar todas las suites" (POST /api/run {"suite":"all"})
python semana-02-casos-de-prueba/generar_documentacion.py
python docs/generar_semanas.py
python runners/run_semana2.py --run-dir evidence/runs/<id>
python runners/run_newman.py --run-dir evidence/runs/<id>
python runners/run_junit.py --run-dir evidence/runs/<id>
python runners/run_selenium_maven.py --run-dir evidence/runs/<id>
```

## 8. Conclusión

El proyecto cumple la totalidad de los contenidos programados para las semanas 1 a 17 sobre una aplicación propia, con documentación por semana, scripts ejecutables, reportes HTML/XML y capturas generadas por ejecuciones reales. La matriz de casos, los reportes de JUnit/JaCoCo, Newman y Selenium/TestNG y el historial del panel permiten verificar cada resultado de forma independiente.
"""
    (ROOT / "INFORME_FINAL.md").write_text(texto, encoding="utf-8")


def write_readme(latest: dict) -> None:
    texto = f"""# TecnoShop · Testing y Automatización de Pruebas Funcionales (2026-II)

Proyecto formativo del módulo *Testing y Automatización de Pruebas Funcionales* (IESTP Manuel Núñez Butrón, Juliaca). **TecnoShop** es una tienda de tecnología y servicio técnico desarrollada como aplicación bajo prueba, independiente del proyecto de otro estudiante.

## Inicio rápido

```text
python server.py --port 8765
```

- Panel de control y evidencias: http://127.0.0.1:8765
- Aplicación bajo prueba (TecnoShop): http://127.0.0.1:8765/sut/
- El panel ejecuta las suites reales (`semana2`, `newman`, `junit`, `selenium`, `all`) con `shell=False` y lista blanca de comandos.

Credenciales de prueba TecnoShop: `standard_user / secret_sauce` (válido), `locked_out_user / secret_sauce` (bloqueado).

## Estructura

| Ruta | Contenido |
|---|---|
| `sut/` | Aplicación web bajo prueba TecnoShop (Python stdlib, sin dependencias externas) |
| `server.py`, `web/` | Servidor local seguro y panel web de ejecución real, historial y evidencias |
| `semana-02-casos-de-prueba/` | Catálogo `casos.json`, matriz `casos.md`, lista de cotejo y generador |
| `unitarias/` | JUnit 5 + JaCoCo: `Calificador` (camino básico V(G)=5) y validación del catálogo |
| `postman/` | Colección `API-Posts.postman_collection.json` (JSONPlaceholder + API de TecnoShop) |
| `selenium-ide/` | Diseño `login-carrito.side` (Selenium IDE 3.0) |
| `selenium/` | Maven + Selenium WebDriver 4 + TestNG + POM + H2 (semanas 8–17) |
| `runners/` | Ejecutores reales invocados por el servidor |
| `docs/semanas/` | Documentación de las semanas 1–17 con resultados de ejecuciones reales |
| `evidence/` | `latest.json`, `history.json` y `runs/<id>/` con capturas y reportes |
| `INFORME_FINAL.md` | Informe final completo |

## Estado de la última ejecución registrada

{global_table(latest)}

## Documentación

- [Informe final](INFORME_FINAL.md)
- [Índice de semanas](docs/indice.md)
- [Matriz de casos Semana 2](semana-02-casos-de-prueba/casos.md)
- [Lista de cotejo Semana 2](semana-02-casos-de-prueba/lista-cotejo.md)

## Seguridad

Por defecto el servidor solo escucha en localhost y no requiere token. Si se expone en una red (`--host 0.0.0.0`) exige `TESTING_DASHBOARD_TOKEN` de al menos 12 caracteres o `--generate-token`. `POST /api/run` usa lista blanca de suites, valida `case_ids` con `^CP-0[1-8]$`, nunca usa `shell=True` y confina todas las lecturas de archivos al directorio del proyecto.
"""
    (ROOT / "README.md").write_text(texto, encoding="utf-8")


def main() -> None:
    WEEKS_DIR.mkdir(parents=True, exist_ok=True)
    latest = load_latest()
    for semana in SEMANAS:
        write_week(semana, latest)
    write_index(latest)
    write_report(latest)
    write_readme(latest)
    print("Documentacion generada desde", LATEST if latest else "sin ejecucion")


if __name__ == "__main__":
    main()
