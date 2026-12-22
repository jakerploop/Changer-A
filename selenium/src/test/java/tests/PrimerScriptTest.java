package tests;

import base.BaseTest;
import org.testng.Assert;
import org.testng.annotations.Test;

/** Semana 8: entorno Selenium WebDriver y primer script. */
public class PrimerScriptTest extends BaseTest {

  @Test
  public void tituloDeLaPagina() {
    driver.get(BaseTest.BASE_URL);
    Assert.assertEquals(driver.getTitle(), "Iniciar sesión · TecnoShop");
  }
}
