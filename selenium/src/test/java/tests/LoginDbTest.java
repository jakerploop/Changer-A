package tests;

import base.BaseTest;
import org.testng.Assert;
import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;
import pages.InventoryPage;
import pages.LoginPage;
import utils.DbUtil;

/** Semana 16: datos de prueba desde H2 en memoria y validación de integridad. */
public class LoginDbTest extends BaseTest {

  @DataProvider(name = "loginDesdeBd")
  public Object[][] datos() throws Exception {
    return DbUtil.datosLogin();
  }

  @Test(dataProvider = "loginDesdeBd")
  public void loginConDatosDeBd(String usuario, String clave, boolean valido, String esperado) {
    LoginPage login = new LoginPage(driver).abrir();
    InventoryPage inventario = login.login(usuario, clave);
    if (valido) {
      Assert.assertEquals(inventario.getTitulo(), esperado);
    } else {
      Assert.assertTrue(login.getError().contains(esperado));
    }
  }

  @Test
  public void integridadDeDatos() throws Exception {
    DbUtil.reiniciar();
    Assert.assertEquals(DbUtil.contarUsuarios(), 3);
  }
}
