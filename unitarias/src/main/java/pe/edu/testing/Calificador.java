package pe.edu.testing;

/** Calificador vigesimal del curso (semanas 3 y 4: camino básico y JUnit 5). */
public class Calificador {

  public static String clasificar(int nota) {
    if (nota < 0 || nota > 20) {
      throw new IllegalArgumentException("Nota fuera de rango");
    }
    if (nota >= 13) {
      if (nota >= 18) {
        return "Excelente";
      }
      return "Aprobado";
    }
    return "Desaprobado";
  }
}
