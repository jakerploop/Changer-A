package pages;

import base.DriverFactory;
import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/** Page Object del carrito de compras. */
public class CartPage {

  private final WebDriver driver;
  private final By checkout = By.id("checkout");

  public CartPage(WebDriver driver) {
    this.driver = driver;
  }

  public CheckoutPage irACheckout() {
    DriverFactory.esperarCarga(driver);
    new WebDriverWait(driver, Duration.ofSeconds(10))
        .until(ExpectedConditions.elementToBeClickable(checkout)).click();
    DriverFactory.esperarCarga(driver);
    return new CheckoutPage(driver);
  }
}
