# Semana 02 — Fundamentos de QA/QC y diseño de casos de prueba

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL1 · **Instrumento:** Lista de cotejo · **Sesión 1**

## 1. Logro de aprendizaje

Identifica las pruebas automatizadas a partir de requerimientos y criterios de aceptación.

## 2. Contenido y desarrollo

- Diferencias entre QA, QC y testing; tipos de pruebas y criterios de automatización.
- Aplicación bajo prueba propia: **TecnoShop**, tienda de tecnología y servicio técnico (`sut/app.py`, servida en `/sut/`).
- Matriz CP-01..CP-08 con Id, caso, objetivo, precondición, pasos, datos, resultado esperado, obtenido, estado, herramienta y evidencia.
- Diseño de pruebas por niveles: unitarias (`unitarias/`), integración API (`postman/`) y funcionales E2E (`runners/run_semana2.py`).

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `semana-02-casos-de-prueba/casos.json` (catálogo canónico)
- `semana-02-casos-de-prueba/casos.md` (matriz con resultados reales)
- `semana-02-casos-de-prueba/lista-cotejo.md`
- `semana-02-casos-de-prueba/generar_documentacion.py`
- `sut/app.py` (TecnoShop)

## 5. Procedimiento y comandos

```text
python server.py --port 8765
python runners/run_semana2.py --run-dir evidence/runs/<id>
python semana-02-casos-de-prueba/generar_documentacion.py
```

## 6. Resultados verificados

Ejecución real vía Selenium WebDriver 4 + Chrome headless sobre `http://127.0.0.1:8765/sut`.

| ID | Caso | Esperado | Obtenido | Estado |
|---|---|---|---|---|
| CP-01 | Login válido | Muestra "Products" | Título mostrado: "Products"; URL: http://127.0.0.1:8765/sut/productos | aprobado |
| CP-02 | Clave incorrecta | Error "do not match" | Mensaje: "Epic sadface: Username and password do not match any user in this service" | aprobado |
| CP-03 | Usuario bloqueado | Error "locked out" | Mensaje: "Epic sadface: Sorry, this user has been locked out." | aprobado |
| CP-04 | Campos vacíos | Error "Username is required" | Mensaje: "Epic sadface: Username is required" | aprobado |
| CP-05 | Agregar producto | Contador del carrito = 1 | Contador del carrito = 1 | aprobado |
| CP-06 | Ordenar por precio | Primer precio = $7.99 | Primer precio = $7.99; primeros 3: ['$7.99', '$25.50', '$49.90'] | aprobado |
| CP-07 | Quitar producto | El contador desaparece | Contadores de carrito presentes: 0 | aprobado |
| CP-08 | Compra completa | Mensaje "Thank you for your order!" | Error durante la ejecución: TimeoutException: Message:  \| URL=http://127.0.0.1:8765/sut/checkout/resumen \| pantalla='TecnoShop Tienda de tecnología y servicio técnico · SUT propio Carrito 1 standard_user Salir Resumen del pedido Envío para Dalton Pinto · Código postal: 21001 Total: $799.00 TecnoShop · Proyecto de Testing y Automatizaci' | fallido |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
