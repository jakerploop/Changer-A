# Semana 13 — Manejo de excepciones en Selenium WebDriver

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL2 · **Instrumento:** Rúbrica · **Sesión 12**

## 1. Logro de aprendizaje

Implementa el manejo de excepciones en Selenium WebDriver para asegurar el correcto funcionamiento de los scripts.

## 2. Contenido y desarrollo

- `NoSuchElementException`, `TimeoutException` y `ElementNotInteractableException` (en Selenium 4 reemplaza a `ElementNotVisibleException`).
- Recuperación ante `StaleElementReferenceException` con reintento controlado.
- Página `/sut/dynamic/1`: el contenedor `#finish` permanece oculto para provocar `ElementNotInteractableException`.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/tests/ExcepcionesTest.java`
- `sut/app.py` (ruta `/sut/dynamic/1`)

## 5. Procedimiento y comandos

```text
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultados reales de `ExcepcionesTest`:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-007 | tests.ExcepcionesTest.elementoNoInteractuable | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-008 | tests.ExcepcionesTest.noSuchElementConTryCatch | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-009 | tests.ExcepcionesTest.recuperacionConReintento | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-010 | tests.ExcepcionesTest.timeoutExceptionConEspera | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
