# Semana 15 — Ciclo de vida y manejo de datos con TestNG

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL3 · **Instrumento:** Rúbrica · **Sesión 14**

## 1. Logro de aprendizaje

Aplica el ciclo de vida a pruebas automatizadas basado en TestNG para un correcto funcionamiento.

## 2. Contenido y desarrollo

- Orden de anotaciones `@BeforeSuite`, `@BeforeClass`, `@BeforeMethod`, `@AfterMethod`, `@AfterClass`, `@AfterSuite`.
- `priority`, `groups`, `dependsOnMethods` y `enabled = false`.
- Parametrización con `@DataProvider` para credenciales válidas, usuario bloqueado, clave incorrecta y campo vacío.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/tests/CicloVidaTest.java`
- `selenium/src/test/java/tests/LoginDataTest.java`

## 5. Procedimiento y comandos

```text
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultados reales de `CicloVidaTest` y `LoginDataTest`:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-001 | tests.CicloVidaTest.primera | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-002 | tests.CicloVidaTest.segunda | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-021 | tests.LoginDataTest.login[standard_user, secret_sauce, true, Products](1) | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-022 | tests.LoginDataTest.login[locked_out_user, secret_sauce, false, locked out](2) | Expected condition failed: waiting for pages.LoginPage$$Lambda$686/0x000001273e247ad8@2dc21583 (tried for 10 seconds with 100 milliseconds interval) | fallido |
| E2E-023 | tests.LoginDataTest.login[standard_user, mala, false, do not match](3) | Expected condition failed: waiting for pages.LoginPage$$Lambda$686/0x000001273e247ad8@d512c1 (tried for 10 seconds with 100 milliseconds interval) | fallido |
| E2E-024 | tests.LoginDataTest.login[, , false, Username is required](4) | Expected condition failed: waiting for pages.LoginPage$$Lambda$686/0x000001273e247ad8@43ee1cf7 (tried for 10 seconds with 100 milliseconds interval) | fallido |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
