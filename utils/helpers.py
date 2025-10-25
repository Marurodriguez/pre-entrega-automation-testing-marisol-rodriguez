from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

def esperar_elemento(driver, locator, timeout=10):
    """Espera hasta que un elemento sea visible, retorna None si no se encuentra"""
    try:
        return WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    except:
        print(f"Elemento no encontrado: {locator}")
        return None

def login(driver, usuario, contraseña):
    """Realiza login en la página saucedemo.com"""
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(contraseña)
    driver.find_element(By.ID, "login-button").click()