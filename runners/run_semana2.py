"""Ejecutor real de la matriz de casos de prueba de la Semana 2 (Selenium WebDriver 4).

Uso (siempre invocado por server.py con una lista fija de argumentos):
    python runners/run_semana2.py --run-dir <directorio_de_evidencias> [--cases CP-01,CP-02]

No simula resultados: cada caso abre una sesión real de Chrome headless contra
TecnoShop (/sut/), captura el resultado obtenido y guarda una captura
de pantalla verificable.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException, WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

ROOT = Path(__file__).resolve().parent.parent
CATALOGUE = ROOT / "semana-02-casos-de-prueba" / "casos.json"
BASE_URL = __import__("os").environ.get("SUT_BASE_URL", "http://127.0.0.1:8765").rstrip("/") + "/sut"
WAIT_SECONDS = 20
MAX_INTENTOS = 2

VALID_IDS = {f"CP-{i:02d}" for i in range(1, 9)}


def iso_now() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def new_driver() -> webdriver.Chrome:
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1366,900")
    options.set_capability("goog:loggingPrefs", {"browser": "SEVERE"})
    return webdriver.Chrome(options=options)


def esperar(driver, by: str, selector: str):
    return WebDriverWait(driver, WAIT_SECONDS).until(
        EC.visibility_of_element_located((by, selector))
    )


def esperar_click(driver, by: str, selector: str):
    return WebDriverWait(driver, WAIT_SECONDS).until(
        EC.element_to_be_clickable((by, selector))
    )


def esperar_carga(driver) -> None:
    """Espera a que el documento alcance readyState=complete tras un envío de formulario."""
    WebDriverWait(driver, WAIT_SECONDS).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )


def login(driver, usuario: str, clave: str) -> None:
    driver.get(BASE_URL)
    esperar(driver, By.ID, "user-name").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(clave)
    esperar_click(driver, By.ID, "login-button").click()
    esperar_carga(driver)
    WebDriverWait(driver, WAIT_SECONDS).until(
        lambda d: len(d.find_elements(By.CSS_SELECTOR, "[data-test='title'], [data-test='error']")) > 0
    )


def login_y_ir_a_productos(driver) -> None:
    login(driver, "standard_user", "secret_sauce")
    esperar(driver, By.CSS_SELECTOR, "[data-test='title']")


def agregar_mochila(driver) -> None:
    esperar_carga(driver)
    esperar_click(driver, By.ID, "add-to-cart-laptop-pro").click()
    esperar_carga(driver)
    esperar(driver, By.CSS_SELECTOR, ".shopping_cart_badge")


def ejecutar_caso(caso: dict, driver: webdriver.Chrome, run_dir: Path) -> dict:
    cid = caso["id"]
    inicio = time.perf_counter()
    obtenido = ""
    error = ""
    estado = "fallido"
    screenshot = ""

    try:
        if cid == "CP-01":
            login(driver, "standard_user", "secret_sauce")
            titulo = esperar(driver, By.CSS_SELECTOR, "[data-test='title']").text.strip()
            obtenido = f"Título mostrado: \"{titulo}\"; URL: {driver.current_url}"
            assert titulo == "Products", f"Se esperaba 'Products', se obtuvo '{titulo}'"
            assert "/sut/productos" in driver.current_url, f"URL inesperada: {driver.current_url}"

        elif cid == "CP-02":
            login(driver, "standard_user", "mala")
            mensaje = esperar(driver, By.CSS_SELECTOR, "[data-test='error']").text.strip().replace("\n", " ")
            obtenido = f"Mensaje: \"{mensaje}\""
            assert "do not match" in mensaje, f"No aparece 'do not match' en: {mensaje}"

        elif cid == "CP-03":
            login(driver, "locked_out_user", "secret_sauce")
            mensaje = esperar(driver, By.CSS_SELECTOR, "[data-test='error']").text.strip().replace("\n", " ")
            obtenido = f"Mensaje: \"{mensaje}\""
            assert "locked out" in mensaje, f"No aparece 'locked out' en: {mensaje}"

        elif cid == "CP-04":
            login(driver, "", "")
            mensaje = esperar(driver, By.CSS_SELECTOR, "[data-test='error']").text.strip().replace("\n", " ")
            obtenido = f"Mensaje: \"{mensaje}\""
            assert "Username is required" in mensaje, f"No aparece 'Username is required' en: {mensaje}"

        elif cid == "CP-05":
            login_y_ir_a_productos(driver)
            agregar_mochila(driver)
            badge = driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge").text.strip()
            obtenido = f"Contador del carrito = {badge}"
            assert badge == "1", f"Se esperaba contador '1', se obtuvo '{badge}'"

        elif cid == "CP-06":
            login_y_ir_a_productos(driver)
            Select(esperar_click(driver, By.CSS_SELECTOR, ".product_sort_container")).select_by_value("lohi")
            WebDriverWait(driver, WAIT_SECONDS).until(
                lambda d: d.find_elements(By.CSS_SELECTOR, ".inventory_item_price")
                and d.find_elements(By.CSS_SELECTOR, ".inventory_item_price")[0].text.strip() == "$7.99"
            )
            precios = [e.text.strip() for e in driver.find_elements(By.CSS_SELECTOR, ".inventory_item_price")]
            obtenido = f"Primer precio = {precios[0]}; primeros 3: {precios[:3]}"
            assert precios[0] == "$7.99", f"Se esperaba '$7.99', se obtuvo '{precios[0]}'"

        elif cid == "CP-07":
            login_y_ir_a_productos(driver)
            agregar_mochila(driver)
            esperar_carga(driver)
            esperar_click(driver, By.ID, "remove-laptop-pro").click()
            esperar_carga(driver)
            WebDriverWait(driver, WAIT_SECONDS).until(
                lambda d: len(d.find_elements(By.CSS_SELECTOR, ".shopping_cart_badge")) == 0
                and len(d.find_elements(By.ID, "add-to-cart-laptop-pro")) == 1
            )
            contadores = driver.find_elements(By.CSS_SELECTOR, ".shopping_cart_badge")
            obtenido = f"Contadores de carrito presentes: {len(contadores)}"
            assert len(contadores) == 0, f"El contador no desapareció ({len(contadores)} presentes)"

        elif cid == "CP-08":
            login_y_ir_a_productos(driver)
            agregar_mochila(driver)
            esperar_carga(driver)
            esperar_click(driver, By.CSS_SELECTOR, ".shopping_cart_link").click()
            esperar_carga(driver)
            esperar_click(driver, By.ID, "checkout").click()
            esperar(driver, By.ID, "first-name").send_keys("Dalton")
            driver.find_element(By.ID, "last-name").send_keys("Pinto")
            driver.find_element(By.ID, "postal-code").send_keys("21001")
            esperar_carga(driver)
            esperar_click(driver, By.ID, "continue").click()
            esperar_carga(driver)
            # Esperar a que el resumen cargue antes de pulsar Finish (evita clics en DOM obsoleto).
            WebDriverWait(driver, WAIT_SECONDS).until(
                lambda d: "Resumen del pedido" in d.find_element(By.TAG_NAME, "body").text
                and len(d.find_elements(By.ID, "finish")) > 0
            )
            esperar_click(driver, By.ID, "finish").click()
            esperar_carga(driver)
            confirmacion = esperar(driver, By.CSS_SELECTOR, "[data-test='complete-header']").text.strip()
            obtenido = f"Mensaje: \"{confirmacion}\"; URL: {driver.current_url}"
            assert confirmacion == "Thank you for your order!", f"Se esperaba 'Thank you for your order!', se obtuvo '{confirmacion}'"

        else:
            raise ValueError(f"Caso no reconocido: {cid}")

        estado = "aprobado"
        error = ""
    except (AssertionError, NoSuchElementException, TimeoutException, WebDriverException, ValueError) as exc:
        estado = "fallido"
        error = f"{type(exc).__name__}: {str(exc).splitlines()[0]}"
        try:
            body = driver.find_element(By.TAG_NAME, "body").text.strip().replace("\n", " ")[:220]
            error += f" | URL={driver.current_url} | pantalla='{body}'"
        except Exception:
            pass
        if not obtenido:
            obtenido = f"Error durante la ejecución: {error}"
    finally:
        shots = run_dir / "screenshots"
        shots.mkdir(parents=True, exist_ok=True)
        try:
            screenshot_path = shots / f"{cid}.png"
            driver.save_screenshot(str(screenshot_path))
            screenshot = str(screenshot_path.relative_to(ROOT)).replace("\\", "/")
        except Exception as exc:
            error = (error + " | " if error else "") + f"No se pudo capturar pantalla: {exc}"

    return {
        "id": cid,
        "nombre": caso["nombre"],
        "descripcion": caso["descripcion"],
        "objetivo": caso["objetivo"],
        "procedimiento": " -> ".join(caso["pasos"]),
        "pasos": caso["pasos"],
        "precondicion": caso["precondicion"],
        "datos": caso["entrada"],
        "datos_detalle": caso["datos"],
        "esperado": caso["resultado_esperado"],
        "obtenido": obtenido,
        "estado": estado,
        "prioridad": caso["prioridad"],
        "tipo": caso["tipo"],
        "evidencia": screenshot,
        "error": error,
        "herramienta": "Selenium WebDriver 4 + Chrome headless",
        "duracion_ms": int((time.perf_counter() - inicio) * 1000),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--cases", default="")
    args = parser.parse_args()

    run_dir = Path(args.run_dir).resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    log_path = run_dir / "selenium.log"
    inicio = time.perf_counter()
    started_at = iso_now()

    catalogue = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    todos = catalogue["casos"]
    if args.cases:
        seleccion = [c.strip() for c in args.cases.split(",") if c.strip()]
        if any(c not in VALID_IDS for c in seleccion):
            raise SystemExit("Identificador de caso inválido")
        casos = [c for c in todos if c["id"] in seleccion]
    else:
        casos = todos

    results = []
    lineas_log = [f"[{started_at}] Inicio Semana 2 | casos={[c['id'] for c in casos]} | URL={BASE_URL}"]
    for caso in casos:
        resultado = None
        for intento in range(1, MAX_INTENTOS + 1):
            driver = None
            try:
                driver = new_driver()
                resultado = ejecutar_caso(caso, driver, run_dir)
            except Exception as exc:
                resultado = {
                    "id": caso["id"],
                    "nombre": caso["nombre"],
                    "descripcion": caso["descripcion"],
                    "objetivo": caso["objetivo"],
                    "procedimiento": " -> ".join(caso["pasos"]),
                    "pasos": caso["pasos"],
                    "precondicion": caso["precondicion"],
                    "datos": caso["entrada"],
                    "datos_detalle": caso["datos"],
                    "esperado": caso["resultado_esperado"],
                    "obtenido": f"No se pudo iniciar el navegador: {exc}",
                    "estado": "fallido",
                    "prioridad": caso["prioridad"],
                    "tipo": caso["tipo"],
                    "evidencia": "",
                    "error": f"{type(exc).__name__}: {exc}",
                    "herramienta": "Selenium WebDriver 4 + Chrome headless",
                    "duracion_ms": 0,
                }
            finally:
                if driver is not None:
                    try:
                        driver.quit()
                    except Exception:
                        pass
            resultado["intentos"] = intento
            reintenable = resultado["estado"] == "fallido" and resultado["error"].startswith(
                ("TimeoutException", "WebDriverException")
            )
            if resultado["estado"] == "aprobado" or not reintenable or intento == MAX_INTENTOS:
                break
            lineas_log.append(
                f"[{iso_now()}] {caso['id']} intento {intento} fallo por tiempo de espera; reintentando"
            )
        results.append(resultado)
        lineas_log.append(
            f"[{iso_now()}] {resultado['id']} {resultado['nombre']}: {resultado['estado'].upper()} "
            f"(intentos={resultado['intentos']}) | esperado='{resultado['esperado']}' "
            f"| obtenido='{resultado['obtenido']}'"
            + (f" | ERROR='{resultado['error']}'" if resultado["error"] else "")
        )

    passed = sum(1 for r in results if r["estado"] == "aprobado")
    failed = len(results) - passed
    payload = {
        "suite": "semana2",
        "tool": "Selenium WebDriver 4 + Chrome headless",
        "started_at": started_at,
        "finished_at": iso_now(),
        "duration_ms": int((time.perf_counter() - inicio) * 1000),
        "total": len(results),
        "passed": passed,
        "failed": failed,
        "cases": results,
    }
    (run_dir / "results.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    lineas_log.append(f"[{iso_now()}] Fin | total={len(results)} aprobados={passed} fallidos={failed}")
    log_path.write_text("\n".join(lineas_log) + "\n", encoding="utf-8")
    print("RESULT_JSON:" + json.dumps(payload, ensure_ascii=False))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
