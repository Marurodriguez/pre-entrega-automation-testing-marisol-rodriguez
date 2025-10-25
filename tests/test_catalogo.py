import pytest
from selenium.webdriver.common.by import By
from utils.helpers import login, esperar_elemento

def test_catalogo(driver):
    # Login
    login(driver, "standard_user", "secret_sauce")

    # Validar título
    titulo = esperar_elemento(driver, (By.CLASS_NAME, "title"), timeout=10)
    assert titulo is not None, "No se encontró el título de la página"
    assert titulo.text == "Products", f"Título incorrecto: {titulo.text}"

    # Verificar productos visibles
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0, "No se encontraron productos en la página"

    # Listar nombre y precio del primero
    primer_producto = productos[0]
    nombre = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"Primer producto: {nombre} - Precio: {precio}")