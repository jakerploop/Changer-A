# Semana 12 — Sincronización y esperas en Selenium WebDriver

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL2 · **Instrumento:** Rúbrica · **Sesión 11**

## 1. Logro de aprendizaje

Implementa el manejo de esperas en Selenium WebDriver para asegurar el correcto funcionamiento de los scripts.

## 2. Contenido y desarrollo

- Espera implícita (`implicitlyWait`), explícita (`WebDriverWait` + `ExpectedConditions`) y fluida (`FluentWait` con `pollingEvery` e `ignoring`).
- No se mezclan esperas implícitas y explícitas en la misma prueba.
- Página `/sut/dynamic/2`: el mensaje `Hello World!` aparece 2 segundos después de pulsar Start.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/tests/EsperasTest.java`
- `sut/app.py` (ruta `/sut/dynamic/2`)

## 5. Procedimiento y comandos

```text
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultados reales de `EsperasTest`:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-004 | tests.EsperasTest.esperaExplicita | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-005 | tests.EsperasTest.esperaFluida | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-006 | tests.EsperasTest.esperaImplicita | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
