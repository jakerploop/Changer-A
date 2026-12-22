package base;

import java.time.Duration;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.edge.EdgeDriver;
import org.openqa.selenium.edge.EdgeOptions;
import org.openqa.selenium.firefox.FirefoxDriver;
import org.openqa.selenium.firefox.FirefoxOptions;

/** Patrón Factory: crea el_driver segun el navegador solicitado (cross browser). */
public class DriverFactory {

  public static WebDriver crear(String navegador) {
    boolean headless = !"false".equalsIgnoreCase(System.getProperty("headless", "true"));
    switch (navegador.toLowerCase()) {
      case "firefox":
        FirefoxOptions fo = new FirefoxOptions();
        if (headless) {
          fo.addArguments("-headless");
        }
        return new FirefoxDriver(fo);
      case "edge":
        EdgeOptions eo = new EdgeOptions();
        if (headless) {
          eo.addArguments("--headless=new", "--no-sandbox", "--disable-dev-shm-usage");
        }
        eo.addArguments("--window-size=1366,900");
        return new EdgeDriver(eo);
      default:
        ChromeOptions co = new ChromeOptions();
        if (headless) {
          co.addArguments("--headless=new", "--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu");
        }
        co.addArguments("--window-size=1366,900");
        return new ChromeDriver(co);
    }
  }

  /** Espera a que el documento alcance readyState=complete tras un envío de formulario. */
  public static void esperarCarga(WebDriver driver) {
    new WebDriverWait(driver, Duration.ofSeconds(10)).until(
        d -> "complete".equals(((JavascriptExecutor) d).executeScript("return document.readyState")));
  }
}
