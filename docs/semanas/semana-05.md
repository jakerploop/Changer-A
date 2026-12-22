# Semana 05 — Diseño de pruebas de integración con Postman

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL1 · **Instrumento:** Rúbrica · **Sesión 4**

## 1. Logro de aprendizaje

Implementa el diseño de pruebas de integración con Postman.

## 2. Contenido y desarrollo

- Códigos HTTP (200, 201, 301, 400, 404, 500) y métodos GET/POST/PUT/PATCH/DELETE.
- Colección `API-Posts.postman_collection.json` con 5 peticiones encadenadas a JSONPlaceholder (`userId` de la petición 1 → petición 2).
- Aserciones `pm.test`: código HTTP, contrato del cuerpo, tiempo de respuesta y variables de colección.
- Extensión con 3 peticiones a la API REST de TecnoShop (`/sut/api/productos`, `/sut/api/productos/1`, `/sut/api/pedidos`).

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `postman/API-Posts.postman_collection.json`

## 5. Procedimiento y comandos

```text
Importar el JSON en Postman → Send → pestaña Test Results
```

## 6. Resultados verificados

Diseño y verificación de las 5 peticiones de la guía (API-01..API-05) y las 3 adicionales de TecnoShop (API-06..API-08).

| ID | Petición | Resultado obtenido | Estado |
|---|---|---|---|
| API-01 | GET post 1 | HTTP 200 en 341 ms \| 3/3 aserciones aprobadas | aprobado |
| API-02 | GET usuario del post | HTTP 200 en 99 ms \| 2/2 aserciones aprobadas | aprobado |
| API-03 | POST crear post | HTTP 201 en 425 ms \| 2/2 aserciones aprobadas | aprobado |
| API-04 | GET post inexistente | HTTP 404 en 54 ms \| 1/1 aserciones aprobadas | aprobado |
| API-05 | DELETE post 1 | HTTP 200 en 442 ms \| 1/1 aserciones aprobadas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
