# Semana 10 — Interacción con elementos del DOM

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL2 · **Instrumento:** Rúbrica · **Sesión 9**

## 1. Logro de aprendizaje

Implementa interacciones con elementos DOM de una página web con Selenium WebDriver.

## 2. Contenido y desarrollo

- `sendKeys`, `click`, `Select` (lista desplegable), casillas de verificación con `isSelected()`.
- Movimiento del puntero con `Actions.moveToElement()` para revelar el texto oculto en hover.
- Flujo de acceso + agregado de Laptop Pro 14 con verificación de la insignia del carrito.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/tests/InteraccionesTest.java`

## 5. Procedimiento y comandos

```text
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultados reales de `InteraccionesTest`:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-011 | tests.InteraccionesTest.casillaDeVerificacion | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-012 | tests.InteraccionesTest.escribirYHacerClic | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-013 | tests.InteraccionesTest.pasarElMouse | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-014 | tests.InteraccionesTest.seleccionarEnLista | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
