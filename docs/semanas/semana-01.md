# Semana 01 — Socialización del sílabo y acta

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** Socialización del sílabo · **Instrumento:** Acta de socialización · **Socialización**

## 1. Logro de aprendizaje

Identifica los aspectos básicos para el desarrollo de la unidad didáctica considerando los lineamientos de socialización.

## 2. Contenido y desarrollo

- Presentación de la unidad didáctica *Testing y Automatización de Pruebas Funcionales* (UC3.C5, 3 créditos, 80 horas, periodo 2026-II).
- Revisión de los tres indicadores de logro (C5.IL1, C5.IL2, C5.IL3), el cronograma de 17 semanas y los instrumentos de evaluación.
- Acuerdos de entrega: repositorio Git, convención de carpetas por semana y evidencias de ejecución real.

## Acta de socialización del sílabo

| Campo | Detalle |
|---|---|
| Institución | I.E.S.T.P. «Manuel Núñez Butrón» — Juliaca |
| Programa de estudios | Desarrollo de Sistemas de Información · Plan 2021 |
| Módulo formativo | N° 2 — Producción de Sistemas de Información y Desarrollo de Pruebas Integrales de Software |
| Unidad didáctica | Testing y Automatización de Pruebas Funcionales (3 créditos, 80 horas) |
| Periodo lectivo | 2026-II · IV periodo académico · Turno I · Sección Única |
| Docente | M.C. Ing. Dayvis Víctor Farfán Gavancho |
| Estudiante | Dalton Daniel Pinto Zapana |
| Temas socializados | Silabo, indicadores C5.IL1 / C5.IL2 / C5.IL3, sesiones 1–16, instrumentos de evaluación y cronograma de entregas |
| Acuerdos | Repositorio único `testing-automatizacion` en `main`, un commit por semana, evidencias de ejecución real en `evidence/` |

> El acta firmada en la sesión presencial se conserva en el expediente del curso; este documento registra el contenido socializado y los acuerdos del repositorio.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `docs/semanas/semana-01.md` (acta de socialización)
- `README.md` con el índice general del proyecto

## 5. Procedimiento y comandos

```text
git status
git log --oneline
```


## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
