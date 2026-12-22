package tests;

import base.BaseTest;
import java.util.List;
import org.openqa.selenium.By;
import org.openqa.selenium.WebElement;
import org.testng.Assert;
import org.testng.annotations.Test;

/** Semana 9: localizadores tradicionales (id, name, className, tagName, CSS, XPath, linkText). */
public class LocalizadoresTest extends BaseTest {

  @Test
  public void localizadoresDeTecnoShop() {
    driver.get(BaseTest.BASE_URL);
    WebElement porId = driver.findElement(By.id("user-name"));
    WebElement porName = driver.findElement(By.name("usuario"));
    WebElement porClase = driver.findElement(By.className("login_logo"));
    WebElement porTag = driver.findElement(By.tagName("input"));
    WebElement porCss = driver.findElement(By.cssSelector("[data-test='login-button']"));
    WebElement porXpath = driver.findElement(By.xpath("//input[@id='password']"));

    Assert.assertTrue(porId.isDisplayed());
    Assert.assertTrue(porName.isDisplayed());
    Assert.assertTrue(porClase.isDisplayed());
    Assert.assertTrue(porTag.isDisplayed());
    Assert.assertEquals(porCss.getAttribute("id"), "login-button");
    Assert.assertEquals(porXpath.getAttribute("id"), "password");
    System.out.println("Placeholder: " + porId.getAttribute("placeholder"));
  }

  @Test
  public void enlaces() {
    driver.get(BaseTest.BASE_URL + "/locators");
    WebElement exacto = driver.findElement(By.linkText("Ver catálogo"));
    WebElement parcial = driver.findElement(By.partialLinkText("catálogo"));
    List<WebElement> todos = driver.findElements(By.tagName("a"));
    Assert.assertTrue(exacto.isDisplayed());
    Assert.assertTrue(parcial.isDisplayed());
    Assert.assertTrue(todos.size() > 5);
  }
}
