package tests;

import base.BaseTest;
import org.testng.Assert;
import org.testng.annotations.Test;
import pages.CheckoutPage;
import pages.InventoryPage;
import pages.LoginPage;

/** Semana 17: proyecto final — compra completa de inicio a fin usando POM. */
public class CompraTest extends BaseTest {

  @Test
  public void comprarLaptopDeInicioAFin() {
    InventoryPage inventario = new LoginPage(driver).abrir()
        .login("standard_user", "secret_sauce");
    CheckoutPage checkout = inventario.agregarLaptop().irAlCarrito().irACheckout();
    checkout.completarDatos("Dalton", "Pinto", "21001").finalizar();
    Assert.assertEquals(checkout.getMensaje(), "Thank you for your order!");
  }
}
