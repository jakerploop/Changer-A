# Semana 17 — Proyecto final: automatización integral de TecnoShop

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL3 · **Instrumento:** Proyecto final · **Sesión 16**

## 1. Logro de aprendizaje

Sustenta la automatización de una aplicación web.

## 2. Contenido y desarrollo

- Recorrido de compra completo con POM: login → catálogo → agregar Laptop Pro 14 → carrito → datos de envío → confirmación «Thank you for your order!».
- Integración de todas las capas verificadas: matriz CP-01..CP-08, JUnit 5 + JaCoCo, Postman/Newman y Selenium + TestNG + H2.
- Panel web `server.py` + `web/` que ejecuta las suites reales y muestra el historial y las evidencias.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/tests/CompraTest.java`
- `INFORME_FINAL.md`
- `README.md`
- `evidence/latest.json`

## 5. Procedimiento y comandos

```text
python server.py --port 8765
POST http://127.0.0.1:8765/api/run  {"suite": "all"}
mvn -f unitarias/pom.xml test
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultado real de la prueba de aceptación `CompraTest` y cifras globales de la última corrida completa:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-003 | tests.CompraTest.comprarLaptopDeInicioAFin | Expected condition failed: waiting for element found by By.id: finish to be clickable, but the element was not visible. (tried for 10 seconds with 500 milliseconds interval) Build info: version: '4.51.0', revision: '35c5fab 35c5fab4a58fa5878edb255eb7747b04ca51a015' System info: os.name: 'Windows 11', os.arch: 'amd64', os.version: '10.0', java.version: '17.0.21.1' Driver info: org.openqa.selenium.chrome.ChromeDriver Capabilities {acceptInsecureCerts: false, browserName: chrome, browserVersion: 159.0.8154.110, chrome: {chromedriverVersion: 159.0.8154.112 (320e043c271..., userDataDir: C:\Users\US | fallido |

### Resumen global de la última ejecución

**Ejecución registrada:** `20261222_102950_a553` · **Finalizada:** 2026-12-22T10:33:29-05:00 · **Totales:** 65 ejecutados / 54 aprobados / 11 fallidos

| Suite | Herramienta | Total | Aprobados | Fallidos |
|---|---|---:|---:|---:|
| semana2 | Selenium WebDriver 4 + Chrome headless | 8 | 7 | 1 |
| newman | Postman + Newman 6 (JSONPlaceholder + TecnoShop) | 8 | 8 | 0 |
| junit | JUnit 5 + Maven Surefire 3.2.5 + JaCoCo | 16 | 16 | 0 |
| selenium | Selenium 4 + TestNG + H2 (Maven) | 33 | 23 | 10 |


## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
