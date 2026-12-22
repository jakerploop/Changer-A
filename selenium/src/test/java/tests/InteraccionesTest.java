package tests;

import base.BaseTest;
import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.interactions.Actions;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.Select;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.testng.Assert;
import org.testng.annotations.Test;

/** Semana 10: escribir, hacer clic, seleccionar en listas, casillas y hover. */
public class InteraccionesTest extends BaseTest {

  @Test
  public void escribirYHacerClic() {
    driver.get(BaseTest.BASE_URL);
    driver.findElement(By.id("user-name")).sendKeys("standard_user");
    driver.findElement(By.id("password")).sendKeys("secret_sauce");
    driver.findElement(By.id("login-button")).click();
    WebDriverWait espera = new WebDriverWait(driver, Duration.ofSeconds(10));
    Assert.assertEquals(
        espera.until(ExpectedConditions.visibilityOfElementLocated(
            By.cssSelector("[data-test='title']"))).getText(), "Products");
    espera.until(ExpectedConditions.elementToBeClickable(By.id("add-to-cart-laptop-pro"))).click();
    Assert.assertEquals(
        espera.until(ExpectedConditions.visibilityOfElementLocated(
            By.className("shopping_cart_badge"))).getText(), "1");
  }

  @Test
  public void seleccionarEnLista() {
    driver.get(BaseTest.BASE_URL + "/locators");
    Select lista = new Select(driver.findElement(By.id("dropdown")));
    lista.selectByVisibleText("Option 2");
    Assert.assertEquals(lista.getFirstSelectedOption().getText(), "Option 2");
  }

  @Test
  public void casillaDeVerificacion() {
    driver.get(BaseTest.BASE_URL + "/locators");
    WebElement casilla = driver.findElement(By.cssSelector("#checkboxes input[name='c1']"));
    if (!casilla.isSelected()) {
      casilla.click();
    }
    Assert.assertTrue(casilla.isSelected());
  }

  @Test
  public void pasarElMouse() {
    driver.get(BaseTest.BASE_URL + "/locators");
    WebElement figura = driver.findElement(By.cssSelector(".figure"));
    new Actions(driver).moveToElement(figura).perform();
    Assert.assertTrue(driver.findElement(By.cssSelector(".figcaption")).isDisplayed());
  }
}
