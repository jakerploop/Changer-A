package utils;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.List;

/** Aislamiento y lectura de datos de prueba desde H2 en memoria (semana 16). */
public class DbUtil {

  private static final String URL = "jdbc:h2:mem:testdb;DB_CLOSE_DELAY=-1";

  public static Connection conectar() throws SQLException {
    return DriverManager.getConnection(URL, "sa", "");
  }

  /** Borra y recrea la tabla antes de cada lectura: cada prueba parte de datos conocidos. */
  public static void reiniciar() throws SQLException {
    try (Connection c = conectar(); Statement s = c.createStatement()) {
      s.execute("DROP TABLE IF EXISTS usuarios");
      s.execute("CREATE TABLE usuarios(id INT AUTO_INCREMENT PRIMARY KEY, "
          + "usuario VARCHAR(50), clave VARCHAR(50), valido BOOLEAN, mensaje VARCHAR(200))");
      s.execute("INSERT INTO usuarios(usuario, clave, valido, mensaje) VALUES "
          + "('standard_user','secret_sauce',true,'Products'),"
          + "('locked_out_user','secret_sauce',false,'locked out'),"
          + "('standard_user','mala',false,'do not match')");
    }
  }

  public static Object[][] datosLogin() throws SQLException {
    reiniciar();
    List<Object[]> filas = new ArrayList<>();
    try (Connection c = conectar();
         Statement s = c.createStatement();
         ResultSet rs = s.executeQuery(
             "SELECT usuario, clave, valido, mensaje FROM usuarios ORDER BY id")) {
      while (rs.next()) {
        filas.add(new Object[] {
            rs.getString(1), rs.getString(2), rs.getBoolean(3), rs.getString(4)
        });
      }
    }
    return filas.toArray(new Object[0][]);
  }

  public static int contarUsuarios() throws SQLException {
    try (Connection c = conectar();
         Statement s = c.createStatement();
         ResultSet rs = s.executeQuery("SELECT COUNT(*) FROM usuarios")) {
      rs.next();
      return rs.getInt(1);
    }
  }
}
