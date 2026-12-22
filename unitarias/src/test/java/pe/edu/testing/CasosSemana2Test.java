package pe.edu.testing;

import static org.junit.jupiter.api.Assertions.*;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

/**
 * Pruebas unitarias (JUnit 5, Arrange-Act-Assert) que validan la integridad del
 * artefacto de diseno de la Semana 2: semana-02-casos-de-prueba/casos.json.
 * No inventan resultados de ejecucion: solo verifican que el diseno este completo.
 */
class CasosSemana2Test {

  private static JsonNode root;
  private static JsonNode casos;

  @BeforeAll
  static void cargarCatalogo() throws IOException {
    Path ruta = Path.of("../semana-02-casos-de-prueba/casos.json").toAbsolutePath().normalize();
    assertTrue(Files.exists(ruta), "No se encontro el catalogo de casos en " + ruta);
    root = new ObjectMapper().readTree(Files.readString(ruta));
    casos = root.get("casos");
  }

  @Test
  @DisplayName("Existen exactamente 8 casos con identificadores unicos CP-01..CP-08")
  void identificadoresUnicos() {
    // Arrange
    Set<String> esperados = new HashSet<>(List.of(
        "CP-01", "CP-02", "CP-03", "CP-04", "CP-05", "CP-06", "CP-07", "CP-08"));
    // Act
    Set<String> obtenidos = new HashSet<>();
    casos.forEach(c -> obtenidos.add(c.get("id").asText()));
    // Assert
    assertEquals(8, casos.size());
    assertEquals(esperados, obtenidos);
  }

  @Test
  @DisplayName("Cada caso contiene todos los campos obligatorios del proceso formal de pruebas")
  void camposObligatorios() {
    List<String> obligatorios = List.of(
        "id", "nombre", "descripcion", "objetivo", "precondicion",
        "pasos", "entrada", "datos", "resultado_esperado", "prioridad", "tipo");

    for (JsonNode caso : casos) {
      String id = caso.get("id").asText();
      for (String campo : obligatorios) {
        JsonNode valor = caso.get(campo);
        assertNotNull(valor, () -> id + " falta el campo " + campo);
        if (valor.isArray()) {
          assertTrue(valor.size() >= 2, () -> id + " debe tener al menos 2 pasos");
          for (JsonNode elemento : valor) {
            assertFalse(elemento.asText().isBlank(),
                () -> id + " tiene un paso vacio en " + campo);
          }
        } else if (valor.isObject()) {
          assertTrue(valor.size() >= 1, () -> id + " tiene el objeto " + campo + " vacio");
        } else {
          assertFalse(valor.isNull() || valor.asText().isBlank(),
              () -> id + " tiene el campo " + campo + " vacio");
        }
      }
      assertTrue(caso.get("pasos").isArray(), () -> id + " debe tener pasos como lista");
    }
  }

  @Test
  @DisplayName("El criterio de aceptacion esta completo (Dado/Cuando/Entonces)")
  void criterioAceptacion() {
    // Arrange
    JsonNode criterio = root.get("criterio_aceptacion");
    // Act & Assert
    assertNotNull(criterio);
    assertTrue(criterio.get("dado").asText().contains("login"));
    assertTrue(criterio.get("cuando").asText().contains("standard_user"));
    assertTrue(criterio.get("entonces").asText().contains("productos"));
  }

  @Test
  @DisplayName("Las prioridades son validas y cubren Alta, Media y Baja")
  void prioridadesValidas() {
    Set<String> prioridades = new HashSet<>();
    casos.forEach(c -> {
      String p = c.get("prioridad").asText();
      assertTrue(Set.of("Alta", "Media", "Baja").contains(p), "Prioridad invalida: " + p);
      prioridades.add(p);
    });
    assertEquals(Set.of("Alta", "Media", "Baja"), prioridades);
  }

  @Test
  @DisplayName("El diseno cubre los flujos criticos del criterio de aceptacion y del carrito")
  void coberturaDeFlujos() {
    String concatenado = casos.toString().toLowerCase();
    assertTrue(concatenado.contains("products"));
    assertTrue(concatenado.contains("do not match"));
    assertTrue(concatenado.contains("locked out"));
    assertTrue(concatenado.contains("username is required"));
    assertTrue(concatenado.contains("thank you for your order"));
  }

  @Test
  @DisplayName("El catalogo no inventa estados aprobados ni resultados obtenidos")
  void sinResultadosInventados() {
    for (JsonNode caso : casos) {
      assertFalse(caso.has("estado"), "El catalogo de diseno no debe contener estados inventados");
      assertFalse(caso.has("resultado_obtenido"), "El catalogo de diseno no debe contener resultados inventados");
    }
    assertFalse(root.toString().contains("\"aprobado\""), "No debe haber resultados aprobados inventados");
    assertTrue(root.get("nota_ejecucion").asText().contains("ejecuciones reales"));
  }
}
