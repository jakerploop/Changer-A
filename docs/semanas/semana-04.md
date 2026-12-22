# Semana 04 — Pruebas unitarias con JUnit 5

> **Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · IESTP Manuel Núñez Butrón · 2026-II  
> **Indicador de logro:** C5.IL1 · **Instrumento:** Rúbrica · **Sesión 3**

## 1. Logro de aprendizaje

Implementa pruebas unitarias usando el framework JUnit 5.

## 2. Contenido y desarrollo

- Estructura Arrange-Act-Assert, anotaciones `@BeforeAll`, `@BeforeEach`, `@AfterEach`, `@AfterAll`, `@DisplayName`.
- Aserciones `assertEquals`, `assertAll`, `assertNotNull`, `assertThrows` y pruebas parametrizadas (`@CsvSource`, `@ValueSource`).
- Verificación unitaria del catálogo de casos (`CasosSemana2Test.java`) y del `Calificador` (`CalificadorTest.java`).
- Comparativa JUnit 5 vs TestNG documentada en el informe.

## 3. Aplicación bajo prueba

**TecnoShop** (`sut/app.py`): tienda de tecnología y servicio técnico con acceso de usuarios, catálogo ordenable, carrito, checkout, laboratorio de localizadores, carga dinámica, formulario de servicio y API REST. Se sirve en `http://127.0.0.1:8765/sut/` mediante `server.py` (también puede iniciarse de forma independiente con `python sut/server.py`).

## 4. Entregables

- `unitarias/src/test/java/pe/edu/testing/CalificadorTest.java`
- `unitarias/src/test/java/pe/edu/testing/CasosSemana2Test.java`
- `unitarias/pom.xml`

## 5. Procedimiento y comandos

```text
mvn -f unitarias/pom.xml test
```

## 6. Resultados verificados

Ejecución real con Maven Surefire; resultados copiados a `evidence/runs/<id>/surefire-reports/`.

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
| JUNIT-11 | pe.edu.testing.CasosSemana2Test.camposObligatorios | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-12 | pe.edu.testing.CasosSemana2Test.sinResultadosInventados | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-13 | pe.edu.testing.CasosSemana2Test.coberturaDeFlujos | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-14 | pe.edu.testing.CasosSemana2Test.prioridadesValidas | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-15 | pe.edu.testing.CasosSemana2Test.identificadoresUnicos | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |
| JUNIT-16 | pe.edu.testing.CasosSemana2Test.criterioAceptacion | Sin fallos: aserciones JUnit 5 satisfechas | aprobado |

## 7. Evidencias

Las capturas, reportes XML/HTML y registros de consola de cada ejecución real se conservan en `evidence/runs/<id>/` y se referencian desde `evidence/latest.json` y `evidence/history.json`. El panel `http://127.0.0.1:8765` permite consultarlas y volver a ejecutar cada suite.
