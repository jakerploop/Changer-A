# Semana 16 — Aislamiento de datos y pruebas con base de datos H2

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL3 · **Instrumento:** Rúbrica · **Sesión 15**

## 1. Logro de aprendizaje

Implementa estrategias de validación de datos para asegurar la integridad de las pruebas funcionales.

## 2. Contenido y desarrollo

- Base de datos H2 en memoria (`jdbc:h2:mem:testdb`) para aislar cada ejecución del estado anterior.
- `DbUtil.reiniciar()` recrea la tabla `usuarios` y siembra datos conocidos antes de cada lectura.
- `@DataProvider` alimentado por SQL real (`SELECT usuario, clave, valido, mensaje`) y prueba de integridad `COUNT(*)`.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/utils/DbUtil.java`
- `selenium/src/test/java/tests/LoginDbTest.java`

## 5. Procedimiento y comandos

```text
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultados reales de `LoginDbTest`:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-025 | tests.LoginDbTest.integridadDeDatos | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-026 | tests.LoginDbTest.loginConDatosDeBd[standard_user, secret_sauce, true, Products](1) | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |
| E2E-027 | tests.LoginDbTest.loginConDatosDeBd[locked_out_user, secret_sauce, false, locked out](2) | Expected condition failed: waiting for pages.LoginPage$$Lambda$686/0x000001273e247ad8@5f81507a (tried for 10 seconds with 100 milliseconds interval) | fallido |
| E2E-028 | tests.LoginDbTest.loginConDatosDeBd[standard_user, mala, false, do not match](3) | Expected condition failed: waiting for pages.LoginPage$$Lambda$686/0x000001273e247ad8@567baa55 (tried for 10 seconds with 100 milliseconds interval) | fallido |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
