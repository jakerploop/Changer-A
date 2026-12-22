package tests;

import base.BaseTest;
import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.NoSuchElementException;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.FluentWait;
import org.openqa.selenium.support.ui.Wait;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.testng.Assert;
import org.testng.annotations.Test;

/** Semana 12: espera implícita, explícita y fluida (no se mezclan en una misma prueba). */
public class EsperasTest extends BaseTest {

  private static final By MENSAJE = By.cssSelector("#finish h4");

  private void iniciarCarga() {
    driver.get(BaseTest.BASE_URL + "/dynamic/2");
    driver.findElement(By.cssSelector("#start button")).click();
  }

  @Test
  public void esperaImplicita() {
    driver.manage().timeouts().implicitlyWait(Duration.ofSeconds(10));
    iniciarCarga();
    Assert.assertEquals(driver.findElement(MENSAJE).getText(), "Hello World!");
  }

  @Test
  public void esperaExplicita() {
    iniciarCarga();
    WebDriverWait espera = new WebDriverWait(driver, Duration.ofSeconds(10));
    WebElement mensaje = espera.until(ExpectedConditions.visibilityOfElementLocated(MENSAJE));
    Assert.assertEquals(mensaje.getText(), "Hello World!");
  }

  @Test
  public void esperaFluida() {
    iniciarCarga();
    Wait<WebDriver> espera = new FluentWait<>(driver)
        .withTimeout(Duration.ofSeconds(15))
        .pollingEvery(Duration.ofMillis(500))
        .ignoring(NoSuchElementException.class);
    WebElement mensaje = espera.until(d -> {
      WebElement e = d.findElement(MENSAJE);
      return e.isDisplayed() ? e : null;
    });
    Assert.assertEquals(mensaje.getText(), "Hello World!");
  }
}
