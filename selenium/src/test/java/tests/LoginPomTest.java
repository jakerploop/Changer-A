package tests;

import base.BaseTest;
import org.testng.Assert;
import org.testng.annotations.Test;
import pages.InventoryPage;
import pages.LoginPage;

/** Semana 14: Page Object Model (localizadores encapsulados en pages/). */
public class LoginPomTest extends BaseTest {

  @Test
  public void loginValidoYAgregarProducto() {
    InventoryPage inventario = new LoginPage(driver).abrir()
        .login("standard_user", "secret_sauce");
    Assert.assertEquals(inventario.getTitulo(), "Products");
    Assert.assertEquals(inventario.agregarLaptop().getCantidadCarrito(), "1");
  }

  @Test
  public void loginInvalido() {
    LoginPage login = new LoginPage(driver).abrir();
    login.login("standard_user", "mala");
    Assert.assertTrue(login.getError().contains("do not match"));
  }
}
