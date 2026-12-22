# Semana 08 — Selenium WebDriver: entorno y primer script

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL2 · **Instrumento:** Lista de cotejo · **Sesión 7**

## 1. Logro de aprendizaje

Instala Selenium WebDriver para elaborar scripts de pruebas funcionales.

## 2. Contenido y desarrollo

- Proyecto Maven `selenium/` con Selenium Java 4.51.0 (Selenium Manager resuelve el driver automáticamente, sin instalar chromedriver a mano).
- Patrón Factory (`base/DriverFactory.java`) con Chrome, Edge y Firefox en modo headless o visible (`-Dheadless=false`).
- Clase base `base/BaseTest.java` con `@BeforeMethod`/`@AfterMethod` y URL configurable por `SUT_BASE_URL`.
- Primer script `tests/PrimerScriptTest.java` que verifica el título «Iniciar sesión · TecnoShop».
- Ejecución cross-browser declarada en `testng.xml` (Chrome y Edge).

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/pom.xml`
- `selenium/testng.xml`
- `selenium/src/test/java/base/DriverFactory.java`
- `selenium/src/test/java/base/BaseTest.java`
- `selenium/src/test/java/tests/PrimerScriptTest.java`

## 5. Procedimiento y comandos

```text
python server.py --port 8765
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Ejecución real de la suite Maven Selenium + TestNG sobre TecnoShop.

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-033 | tests.PrimerScriptTest.tituloDeLaPagina | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
