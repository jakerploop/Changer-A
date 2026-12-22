package base;

import org.openqa.selenium.WebDriver;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Optional;
import org.testng.annotations.Parameters;

/** Clase base heredada por todas las pruebas funcionales. */
public class BaseTest {

  public static final String BASE_URL = System.getenv()
      .getOrDefault("SUT_BASE_URL", "http://127.0.0.1:8765/sut")
      .replaceAll("/+$", "");

  protected WebDriver driver;

  @BeforeMethod
  @Parameters("browser")
  public void setUp(@Optional("chrome") String browser) {
    driver = DriverFactory.crear(browser);
    driver.manage().window().maximize();
  }

  @AfterMethod(alwaysRun = true)
  public void tearDown() {
    if (driver != null) {
      driver.quit();
    }
  }

  /** Espera a que el documento termine de cargarse antes de encadenar otro clic de navegación. */
  protected void esperarCarga() {
    DriverFactory.esperarCarga(driver);
  }
}
