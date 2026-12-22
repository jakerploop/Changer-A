package tests;

import base.BaseTest;
import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.ElementNotInteractableException;
import org.openqa.selenium.NoSuchElementException;
import org.openqa.selenium.StaleElementReferenceException;
import org.openqa.selenium.TimeoutException;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.testng.Assert;
import org.testng.annotations.Test;

/**
 * Semana 13: manejo de excepciones. En Selenium 4 ElementNotVisibleException
 * fue reemplazado por ElementNotInteractableException.
 */
public class ExcepcionesTest extends BaseTest {

  @Test
  public void noSuchElementConTryCatch() {
    driver.get(BaseTest.BASE_URL);
    boolean capturada = false;
    try {
      driver.findElement(By.id("no-existe"));
    } catch (NoSuchElementException e) {
      capturada = true;
      System.out.println("Capturada: " + e.getClass().getSimpleName());
    }
    Assert.assertTrue(capturada);
  }

  @Test
  public void timeoutExceptionConEspera() {
    driver.get(BaseTest.BASE_URL);
    WebDriverWait espera = new WebDriverWait(driver, Duration.ofSeconds(2));
    Assert.expectThrows(TimeoutException.class,
        () -> espera.until(ExpectedConditions.visibilityOfElementLocated(By.id("no-existe"))));
  }

  @Test
  public void elementoNoInteractuable() {
    driver.get(BaseTest.BASE_URL + "/dynamic/1");
    Assert.expectThrows(ElementNotInteractableException.class,
        () -> driver.findElement(By.id("finish")).click());
  }

  @Test
  public void recuperacionConReintento() {
    driver.get(BaseTest.BASE_URL);
    clicConReintento(By.id("login-button"));
    Assert.assertTrue(driver.findElement(By.cssSelector("[data-test='error']")).isDisplayed());
  }

  private void clicConReintento(By localizador) {
    for (int intento = 1; intento <= 3; intento++) {
      try {
        driver.findElement(localizador).click();
        return;
      } catch (StaleElementReferenceException e) {
        System.out.println("Reintento " + intento);
      }
    }
    throw new RuntimeException("No se pudo hacer clic en " + localizador);
  }
}
