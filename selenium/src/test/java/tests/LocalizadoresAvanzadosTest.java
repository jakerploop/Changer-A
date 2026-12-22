package tests;

import static org.openqa.selenium.support.locators.RelativeLocator.with;

import base.BaseTest;
import java.time.Duration;
import java.util.List;
import org.openqa.selenium.By;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.Select;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.testng.Assert;
import org.testng.annotations.Test;

/** Semana 11: localizadores relativos (above, below, near, left, right), XPath y CSS. */
public class LocalizadoresAvanzadosTest extends BaseTest {

  private void login() {
    driver.get(BaseTest.BASE_URL);
    driver.findElement(By.id("user-name")).sendKeys("standard_user");
    driver.findElement(By.id("password")).sendKeys("secret_sauce");
    driver.findElement(By.id("login-button")).click();
    new WebDriverWait(driver, Duration.ofSeconds(10))
        .until(ExpectedConditions.visibilityOfElementLocated(By.cssSelector("[data-test='title']")));
  }

  @Test
  public void relativosArribaAbajoYCerca() {
    driver.get(BaseTest.BASE_URL);
    WebElement usuario = driver.findElement(By.id("user-name"));
    WebElement clave = driver.findElement(with(By.tagName("input")).below(usuario));
    WebElement boton = driver.findElement(with(By.tagName("button")).below(clave));
    WebElement arriba = driver.findElement(with(By.tagName("input")).above(clave));
    WebElement cercano = driver.findElement(with(By.cssSelector("input,button")).near(clave));
    Assert.assertEquals(clave.getAttribute("id"), "password");
    Assert.assertEquals(boton.getAttribute("id"), "login-button");
    Assert.assertEquals(arriba.getAttribute("id"), "user-name");
    Assert.assertTrue(List.of("user-name", "login-button").contains(cercano.getAttribute("id")));
  }

  @Test
  public void relativosIzquierdaYDerecha() {
    driver.get(BaseTest.BASE_URL + "/locators");
    WebElement centro = driver.findElement(
        By.xpath("//div[normalize-space(text())='TecnoShop']"));
    WebElement carrito = driver.findElement(
        with(By.id("carrito-relativo")).toRightOf(centro));
    WebElement menu = driver.findElement(
        with(By.id("menu-lateral")).toLeftOf(centro));
    Assert.assertTrue(carrito.isDisplayed());
    Assert.assertTrue(menu.isDisplayed());
  }

  @Test
  public void xpathYCssCombinados() {
    login();
    WebElement botonLaptop = driver.findElement(By.xpath(
        "//h3[text()='Laptop Pro 14']/ancestor::div[@data-test='inventory-item']//button"));
    Assert.assertEquals(botonLaptop.getText(), "Add to cart");
    WebElement segundo = driver.findElement(
        By.cssSelector(".product:nth-child(2) .inventory_item_name"));
    Assert.assertTrue(segundo.isDisplayed());
  }

  @Test
  public void ordenarConSelect() {
    login();
    Select orden = new Select(driver.findElement(By.className("product_sort_container")));
    orden.selectByValue("lohi");
    List<WebElement> precios = driver.findElements(By.className("inventory_item_price"));
    Assert.assertEquals(precios.get(0).getText(), "$7.99");
  }
}
