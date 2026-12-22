# Lista de cotejo — Semana 2 (C5.IL1)

**Indicador:** C5.IL1. Describe técnicas de desarrollo de script en función del proceso formal de pruebas.  
**Instrumento:** Lista de cotejo · **Sistema bajo prueba:** TecnoShop (`http://127.0.0.1:8765/sut/`)

| N° | Criterio de verificación | Cumplimiento | Evidencia |
| --- | --- | --- | --- |
| 1 | Diferencia QA (prevención), QC (detección) y Testing (ejecución) | CUMPLIDO | `casos.md` §2 |
| 2 | Describe tipos de pruebas (unitarias, integración, funcionales) | CUMPLIDO | `casos.md` §3 |
| 3 | Justifica cuándo conviene automatizar (regresión, repetitividad) | CUMPLIDO | `casos.md` §3 |
| 4 | Redacta criterio de aceptación en formato Dado/Cuando/Entonces | CUMPLIDO | `casos.md` §1 · validado por `unitarias/src/test/java/pe/edu/testing/CasosSemana2Test.java` |
| 5 | Matriz con IDs, descripción, precondición, pasos, entrada, resultado esperado y prioridad | CUMPLIDO | `casos.md` §4 · `casos.json` · validado por `CasosSemana2Test` |
| 6 | Cobertura de flujos críticos (login válido, errores, carrito, compra) | CUMPLIDO | `casos.md` §4 · validado por `CasosSemana2Test` |
| 7 | Ejecución real de los casos con resultados obtenidos y estados | CUMPLIDO | `evidence/latest.json` · `evidence/runs/` · `casos.md` §5 |
| 8 | Evidencias verificables (capturas, logs, reportes) | CUMPLIDO | `evidence/runs/*/screenshots/`, `selenium.log` |
| 9 | Diseño de script de interfaz en Selenium IDE | CUMPLIDO (diseño; ejecución requiere extensión) | `selenium-ide/login-carrito.side` |
| 10 | Pruebas unitarias del artefacto de diseño con JUnit 5 | CUMPLIDO | `unitarias/` · `evidence/runs/*/surefire-reports/` |
| 11 | Pruebas de integración API con Postman/Newman | CUMPLIDO | `postman/API-Posts.postman_collection.json` · `reporte-api.html` |
| 12 | Aplicación web con conexión real a los ejecutores de pruebas | CUMPLIDO | `server.py` · `web/` · `README.md` |

**Estado de la ejecución funcional:** 7/8 aprobados en la última ejecución registrada.
