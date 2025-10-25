import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from utils.helpers import login, esperar_elemento

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_login_exitoso(driver):
    login(driver, "standard_user", "secret_sauce")

    # Verificar URL
    assert "/inventory.html" in driver.current_url, "No se redirigió a /inventory.html"

    # Verificar encabezado "Products"
    encabezado = esperar_elemento(driver, (By.CLASS_NAME, "title"), timeout=10)
    assert encabezado is not None, "No se encontró el título de la página"
    assert encabezado.text == "Products", f"Título incorrecto: {encabezado.text}"