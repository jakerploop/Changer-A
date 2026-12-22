package tests;

import base.BaseTest;
import org.testng.Assert;
import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;
import pages.InventoryPage;
import pages.LoginPage;

/** Semana 15: parametrización de credenciales con @DataProvider. */
public class LoginDataTest extends BaseTest {

  @DataProvider(name = "credenciales")
  public Object[][] credenciales() {
    return new Object[][] {
        {"standard_user", "secret_sauce", true, "Products"},
        {"locked_out_user", "secret_sauce", false, "locked out"},
        {"standard_user", "mala", false, "do not match"},
        {"", "", false, "Username is required"}
    };
  }

  @Test(dataProvider = "credenciales")
  public void login(String usuario, String clave, boolean valido, String esperado) {
    LoginPage login = new LoginPage(driver).abrir();
    InventoryPage inventario = login.login(usuario, clave);
    if (valido) {
      Assert.assertEquals(inventario.getTitulo(), esperado);
    } else {
      Assert.assertTrue(login.getError().contains(esperado));
    }
  }
}
