# Semana 09 — Localizadores tradicionales en Selenium

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL2 · **Instrumento:** Rúbrica · **Sesión 8**

## 1. Logro de aprendizaje

Implementa estrategias de localización de elementos HTML usando Selenium WebDriver.

## 2. Contenido y desarrollo

- Localizadores `id`, `name`, `className`, `tagName`, `cssSelector`, `xpath`, `linkText` y `partialLinkText`.
- Aplicación sobre el formulario de acceso y el laboratorio `/sut/locators` de TecnoShop.
- `findElements` para comprobar la cantidad de enlaces del DOM.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium/src/test/java/tests/LocalizadoresTest.java`

## 5. Procedimiento y comandos

```text
mvn -f selenium/pom.xml test
```

## 6. Resultados verificados

Resultados reales de `LocalizadoresTest`:

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| E2E-019 | tests.LocalizadoresTest.enlaces | expected [true] but found [false] | fallido |
| E2E-020 | tests.LocalizadoresTest.localizadoresDeTecnoShop | Sin fallos: aserciones TestNG/Selenium satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
