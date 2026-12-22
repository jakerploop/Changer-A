package pages;

import base.BaseTest;
import base.DriverFactory;
import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.NoSuchElementException;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.FluentWait;
import org.openqa.selenium.support.ui.Wait;

/** Page Object de la pantalla de acceso de TecnoShop. */
public class LoginPage {

  private final WebDriver driver;
  private final By usuario = By.id("user-name");
  private final By clave = By.id("password");
  private final By boton = By.id("login-button");
  private final By error = By.cssSelector("[data-test='error']");
  private final By titulo = By.cssSelector("[data-test='title']");

  public LoginPage(WebDriver driver) {
    this.driver = driver;
  }

  public LoginPage abrir() {
    driver.get(BaseTest.BASE_URL);
    return this;
  }

  /** Envía el formulario y espera a que termine la navegación (éxito o error). */
  public InventoryPage login(String user, String pass) {
    driver.findElement(usuario).sendKeys(user);
    driver.findElement(clave).sendKeys(pass);
    DriverFactory.esperarCarga(driver);
    driver.findElement(boton).click();
    DriverFactory.esperarCarga(driver);
    Wait<WebDriver> espera = new FluentWait<>(driver)
        .withTimeout(Duration.ofSeconds(10))
        .pollingEvery(Duration.ofMillis(100))
        .ignoring(NoSuchElementException.class);
    espera.until(d -> d.findElement(titulo).isDisplayed() || d.findElement(error).isDisplayed());
    return new InventoryPage(driver);
  }

  public String getError() {
    return driver.findElement(error).getText();
  }
}
