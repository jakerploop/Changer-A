package tests;

import org.testng.Assert;
import org.testng.annotations.*;

/** Semana 15: orden de anotaciones, prioridad, grupos, dependencias y prueba omitida. */
public class CicloVidaTest {

  @BeforeSuite public void antesSuite() { System.out.println("1 BeforeSuite"); }
  @BeforeClass public void antesClase() { System.out.println("2 BeforeClass"); }
  @BeforeMethod public void antesMetodo() { System.out.println("3 BeforeMethod"); }

  @Test(priority = 1, groups = "humo")
  public void primera() {
    System.out.println("4 Test primera");
    Assert.assertEquals(2 + 2, 4);
  }

  @Test(priority = 2, dependsOnMethods = "primera")
  public void segunda() {
    System.out.println("4 Test segunda");
    Assert.assertTrue("testng".startsWith("test"));
  }

  @Test(enabled = false)
  public void omitida() { }

  @AfterMethod public void despuesMetodo() { System.out.println("5 AfterMethod"); }
  @AfterClass public void despuesClase() { System.out.println("6 AfterClass"); }
  @AfterSuite public void despuesSuite() { System.out.println("7 AfterSuite"); }
}
