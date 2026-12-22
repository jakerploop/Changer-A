# Semana 11 — Localizadores relativos y selectores avanzados

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL2 · **Instrumento:** Rúbrica · **Sesión 10**

## 1. Logro de aprendizaje

Implementa estrategias avanzadas de localización de elementos HTML usando Selenium WebDriver.

## 2. Contenido y desarrollo

- API `RelativeLocator.with()`: `below`, `above`, `near`, `toLeftOf`, `toRightOf`.
- XPath combinado (`//h3[text()='Laptop Pro 14']/ancestor::div[...]//button`) y CSS de posición.
- Selección por valor en el combo de ordenamiento del catálogo (`lohi`, precio menor a mayor).

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/tests/LocalizadoresAvanzadosTest.java`

## 5. Procedimiento y comandos

```text
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultados reales de `LocalizadoresAvanzadosTest`:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-015 | tests.LocalizadoresAvanzadosTest.ordenarConSelect | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-016 | tests.LocalizadoresAvanzadosTest.relativosArribaAbajoYCerca | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-017 | tests.LocalizadoresAvanzadosTest.relativosIzquierdaYDerecha | Cannot locate an element using [unknown locator] For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception Build info: version: '4.51.0', revision: '35c5fab 35c5fab4a58fa5878edb255eb7747b04ca51a015' System info: os.name: 'Windows 11', os.arch: 'amd64', os.version: '10.0', java.version: '17.0.21.1' Driver info: driver.version: RemoteWebDriver | fallido |
| E2E-018 | tests.LocalizadoresAvanzadosTest.xpathYCssCombinados | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
