package pages;

import base.DriverFactory;
import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/** Page Object del flujo de datos de envío y confirmación de pedido. */
public class CheckoutPage {

  private final WebDriver driver;
  private final By nombre = By.id("first-name");
  private final By apellido = By.id("last-name");
  private final By postal = By.id("postal-code");
  private final By continuar = By.id("continue");
  private final By finalizar = By.id("finish");
  private final By mensaje = By.className("complete-header");

  public CheckoutPage(WebDriver driver) {
    this.driver = driver;
  }

  private WebDriverWait espera() {
    return new WebDriverWait(driver, Duration.ofSeconds(10));
  }

  public CheckoutPage completarDatos(String n, String a, String p) {
    espera().until(ExpectedConditions.visibilityOfElementLocated(nombre)).sendKeys(n);
    espera().until(ExpectedConditions.visibilityOfElementLocated(apellido)).sendKeys(a);
    espera().until(ExpectedConditions.visibilityOfElementLocated(postal)).sendKeys(p);
    DriverFactory.esperarCarga(driver);
    espera().until(ExpectedConditions.elementToBeClickable(continuar)).click();
    DriverFactory.esperarCarga(driver);
    return this;
  }

  public CheckoutPage finalizar() {
    DriverFactory.esperarCarga(driver);
    espera().until(ExpectedConditions.elementToBeClickable(finalizar)).click();
    DriverFactory.esperarCarga(driver);
    return this;
  }

  public String getMensaje() {
    return espera().until(ExpectedConditions.visibilityOfElementLocated(mensaje)).getText();
  }
}
