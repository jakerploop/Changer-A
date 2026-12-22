package pages;

import base.DriverFactory;
import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/** Page Object del catálogo de productos de TecnoShop. */
public class InventoryPage {

  private final WebDriver driver;
  private final By titulo = By.cssSelector("[data-test='title']");
  private final By agregarLaptop = By.id("add-to-cart-laptop-pro");
  private final By insignia = By.className("shopping_cart_badge");
  private final By carrito = By.className("shopping_cart_link");
  private final By ordenar = By.className("product_sort_container");

  public InventoryPage(WebDriver driver) {
    this.driver = driver;
  }

  public String getTitulo() {
    return new WebDriverWait(driver, Duration.ofSeconds(10))
        .until(ExpectedConditions.visibilityOfElementLocated(titulo)).getText();
  }

  public InventoryPage agregarLaptop() {
    DriverFactory.esperarCarga(driver);
    new WebDriverWait(driver, Duration.ofSeconds(10))
        .until(ExpectedConditions.elementToBeClickable(agregarLaptop)).click();
    DriverFactory.esperarCarga(driver);
    new WebDriverWait(driver, Duration.ofSeconds(10))
        .until(ExpectedConditions.visibilityOfElementLocated(insignia));
    return this;
  }

  public String getCantidadCarrito() {
    return new WebDriverWait(driver, Duration.ofSeconds(10))
        .until(ExpectedConditions.visibilityOfElementLocated(insignia)).getText();
  }

  public CartPage irAlCarrito() {
    DriverFactory.esperarCarga(driver);
    new WebDriverWait(driver, Duration.ofSeconds(10))
        .until(ExpectedConditions.elementToBeClickable(carrito)).click();
    DriverFactory.esperarCarga(driver);
    return new CartPage(driver);
  }

  public String primerPrecio() {
    return driver.findElement(By.className("inventory_item_price")).getText();
  }

  public org.openqa.selenium.support.ui.Select selectorOrden() {
    return new org.openqa.selenium.support.ui.Select(driver.findElement(ordenar));
  }
}
