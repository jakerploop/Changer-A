# Semana 07 — Pruebas funcionales con Selenium IDE y GitHub

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL2 · **Instrumento:** Rúbrica · **Sesión 6**

## 1. Logro de aprendizaje

Identifica la automatización de pruebas funcionales utilizando el framework Selenium IDE.

## 2. Contenido y desarrollo

- Diseño del script `.side` (formato Selenium IDE 3.0) sobre **TecnoShop**: `open /`, `type id=user-name`, `type id=password`, `click id=login-button`, `assertText css=[data-test='title'] → Products`, `click id=add-to-cart-laptop-pro`, `assertText css=.shopping_cart_badge → 1`.
- Publicación del repositorio en GitHub y flujo de commits por entrega.
- Nota honesta: Selenium IDE requiere la extensión del navegador para su reproducción interactiva; el panel no lo ejecuta. El mismo flujo sí se ejecuta de forma real con WebDriver en CP-01, CP-02 y CP-03.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `selenium-ide/login-carrito.side`

## 5. Procedimiento y comandos

```text
Selenium IDE → Open project → login-carrito.side → Run current test
```

## 6. Resultados verificados

Entregable de diseño (.side). Resultado real del flujo equivalente ejecutado por WebDriver:

| ID | Caso | Esperado | Obtenido | Estado |
|---|---|---|---|---|
| CP-01 | Login válido | Muestra "Products" | Título mostrado: "Products"; URL: http://127.0.0.1:8765/sut/productos | aprobado |
| CP-02 | Clave incorrecta | Error "do not match" | Mensaje: "Epic sadface: Username and password do not match any user in this service" | aprobado |
| CP-03 | Usuario bloqueado | Error "locked out" | Mensaje: "Epic sadface: Sorry, this user has been locked out." | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
