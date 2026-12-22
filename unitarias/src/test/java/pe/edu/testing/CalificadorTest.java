package pe.edu.testing;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.*;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.ValueSource;

/** Pruebas unitarias del camino básico (5 caminos) y valores límite. */
class CalificadorTest {

  @BeforeAll
  static void inicioClase() { System.out.println("BeforeAll"); }

  @BeforeEach
  void antes() { System.out.println("BeforeEach"); }

  @AfterEach
  void despues() { System.out.println("AfterEach"); }

  @AfterAll
  static void finClase() { System.out.println("AfterAll"); }

  @Test
  @DisplayName("C3: nota 19 es Excelente")
  void excelente() {
    // Arrange
    int nota = 19;
    // Act
    String resultado = Calificador.clasificar(nota);
    // Assert
    assertEquals("Excelente", resultado);
  }

  @Test
  @DisplayName("C4 y C5: aprobado y desaprobado")
  void aprobadoYDesaprobado() {
    assertAll(
        () -> assertEquals("Aprobado", Calificador.clasificar(15)),
        () -> assertEquals("Desaprobado", Calificador.clasificar(10)),
        () -> assertNotNull(Calificador.clasificar(0))
    );
  }

  @ParameterizedTest
  @CsvSource({"20,Excelente", "18,Excelente", "17,Aprobado", "13,Aprobado",
      "12,Desaprobado", "0,Desaprobado"})
  @DisplayName("Valores límite")
  void limites(int nota, String esperado) {
    assertEquals(esperado, Calificador.clasificar(nota));
  }

  @ParameterizedTest
  @ValueSource(ints = {-1, 21})
  @DisplayName("C1 y C2: fuera de rango lanza excepción")
  void fueraDeRango(int nota) {
    assertThrows(IllegalArgumentException.class, () -> Calificador.clasificar(nota));
  }
}
