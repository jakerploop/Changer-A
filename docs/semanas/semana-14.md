# Semana 14 — Page Object Model (POM)

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL3 · **Instrumento:** Rúbrica · **Sesión 13**

## 1. Logro de aprendizaje

Aplica el uso de patrones en el diseño de pruebas automatizadas para estructurar correctamente los scripts.

## 2. Contenido y desarrollo

- Separación de responsabilidades: `pages/` encapsula localizadores y acciones; `tests/` solo declara aserciones.
- Page Objects: `LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage` con encadenamiento fluido.
- Ejecución de `LoginPomTest` en Chrome y Edge según `testng.xml`.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/pages/LoginPage.java`
- `selenium/src/test/java/pages/InventoryPage.java`
- `selenium/src/test/java/pages/CartPage.java`
- `selenium/src/test/java/pages/CheckoutPage.java`
- `selenium/src/test/java/tests/LoginPomTest.java`

## 5. Procedimiento y comandos

```text
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultados reales de `LoginPomTest`:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-029 | tests.LoginPomTest.loginInvalido | Expected condition failed: waiting for pages.LoginPage$$Lambda$686/0x000001273e247ad8@40e7aea9 (tried for 10 seconds with 100 milliseconds interval) | fallido |
| E2E-030 | tests.LoginPomTest.loginInvalido | Expected condition failed: waiting for pages.LoginPage$$Lambda$686/0x000001273e247ad8@5529fd4e (tried for 10 seconds with 100 milliseconds interval) | fallido |
| E2E-031 | tests.LoginPomTest.loginValidoYAgregarProducto | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-032 | tests.LoginPomTest.loginValidoYAgregarProducto | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
