# Semana 06 — Automatización de pruebas de integración con Newman

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL1 · **Instrumento:** Rúbrica · **Sesión 5**

## 1. Logro de aprendizaje

Implementa pruebas de integración automatizadas utilizando Postman/Newman.

## 2. Contenido y desarrollo

- Ejecución de la colección desde consola con Newman 6 (flujo encadenado, 8 peticiones).
- Generación de reporte HTML verificable con las peticiones, códigos HTTP y aserciones aprobadas.
- El ejecutor `runners/run_newman.py` invoca Newman con `shell=False` y guarda `newman.json` y `reporte-api.html` en la carpeta de evidencias.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `postman/reporte-api.html`
- `runners/run_newman.py`
- `evidence/runs/<id>/newman.json`

## 5. Procedimiento y comandos

```text
newman run postman/API-Posts.postman_collection.json -r cli,json
python runners/run_newman.py --run-dir evidence/runs/<id>
```

## 6. Resultados verificados

Ejecución real de las 8 peticiones de la colección (JSONPlaceholder + TecnoShop).

| ID | Petición | Resultado obtenido | Estado |
|---|---|---|---|
| API-01 | GET post 1 | HTTP 200 en 341 ms \| 3/3 aserciones aprobadas | aprobado |
| API-02 | GET usuario del post | HTTP 200 en 99 ms \| 2/2 aserciones aprobadas | aprobado |
| API-03 | POST crear post | HTTP 201 en 425 ms \| 2/2 aserciones aprobadas | aprobado |
| API-04 | GET post inexistente | HTTP 404 en 54 ms \| 1/1 aserciones aprobadas | aprobado |
| API-05 | DELETE post 1 | HTTP 200 en 442 ms \| 1/1 aserciones aprobadas | aprobado |
| API-06 | GET catálogo TecnoShop | HTTP 200 en 16 ms \| 3/3 aserciones aprobadas | aprobado |
| API-07 | GET producto 1 TecnoShop | HTTP 200 en 5 ms \| 2/2 aserciones aprobadas | aprobado |
| API-08 | POST pedido TecnoShop | HTTP 201 en 6 ms \| 2/2 aserciones aprobadas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
