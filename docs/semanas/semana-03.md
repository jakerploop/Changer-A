# Semana 03 — Método del camino básico y cobertura de código

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL1 · **Instrumento:** Rúbrica · **Sesión 2**

## 1. Logro de aprendizaje

Aplica las pruebas de caja blanca para el diseño de pruebas unitarias.

## 2. Contenido y desarrollo

- Grafo de flujo, aristas, nodos y complejidad ciclomática V(G) = E − N + 2.
- Los 5 caminos independientes del método `Calificador.clasificar(int nota)` (escala vigesimal).
- Instrumentación de cobertura con JaCoCo mediante `unitarias/pom.xml`.

### Grafo de flujo de `Calificador.clasificar(int nota)`

```text
Nodos: 1 nota<0 | 2 nota>20 | 3 throw | 4 nota>=13 | 5 nota>=18
       6 Excelente | 7 Aprobado | 8 Desaprobado | 9 fin
Aristas: 1→3, 1→2, 2→3, 2→4, 4→5, 4→8, 5→6, 5→7, 3→9, 6→9, 7→9, 8→9
E = 12, N = 9  ⇒  V(G) = E − N + 2 = 12 − 9 + 2 = 5 (4 decisiones + 1)
```

| Camino | Ruta | Entrada | Resultado esperado |
|---|---|---|---|
| C1 | 1-3-9 | -1 | `IllegalArgumentException` |
| C2 | 1-2-3-9 | 21 | `IllegalArgumentException` |
| C3 | 1-2-4-5-6-9 | 19 | `Excelente` |
| C4 | 1-2-4-5-7-9 | 15 | `Aprobado` |
| C5 | 1-2-4-8-9 | 10 | `Desaprobado` |


## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `unitarias/src/main/java/pe/edu/testing/Calificador.java`
- `docs/semanas/semana-03.md`
- `unitarias/target/site/jacoco/index.html`

## 5. Procedimiento y comandos

```text
mvn -f unitarias/pom.xml test
```

### Cobertura JaCoCo real (`unitarias/target/site/jacoco/jacoco.xml`, copiada a `evidence/runs/<id>/jacoco/`)

| Métrica | Cubierto | No cubierto | % |
|---|---:|---:|---:|
| Instruction | 22 | 3 | 88.0 % |
| Branch | 8 | 0 | 100.0 % |
| Line | 7 | 1 | 87.5 % |
| Complexity | 5 | 1 | 83.3 % |
| Method | 1 | 1 | 50.0 % |
| Class | 1 | 0 | 100.0 % |

## 6. Resultados verificados

La cobertura se mide al ejecutar `mvn test` (JaCoCo `prepare-agent` + `report` en fase `test`).

| ID | Prueba | Resultado | Estado |
|---|---|---|---|
| JUNIT-01 | pe.edu.testing.CalificadorTest.fueraDeRango(int)[1] | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-02 | pe.edu.testing.CalificadorTest.fueraDeRango(int)[2] | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-03 | pe.edu.testing.CalificadorTest.aprobadoYDesaprobado | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-04 | pe.edu.testing.CalificadorTest.limites(int, String)[1] | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-05 | pe.edu.testing.CalificadorTest.limites(int, String)[2] | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-06 | pe.edu.testing.CalificadorTest.limites(int, String)[3] | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-07 | pe.edu.testing.CalificadorTest.limites(int, String)[4] | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-08 | pe.edu.testing.CalificadorTest.limites(int, String)[5] | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-09 | pe.edu.testing.CalificadorTest.limites(int, String)[6] | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-10 | pe.edu.testing.CalificadorTest.excelente | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
