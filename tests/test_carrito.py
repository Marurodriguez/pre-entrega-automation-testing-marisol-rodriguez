# tests/test_carrito.py
import pytest
from selenium.webdriver.common.by import By
from utils.helpers import login, esperar_elemento

def test_agregar_carrito(driver):
    # Login
    login(driver, "standard_user", "secret_sauce")

    # Agregar primer producto
    primer_producto_btn = esperar_elemento(driver, (By.CLASS_NAME, "btn_inventory"), timeout=10)
    assert primer_producto_btn is not None, "No se encontró el botón de agregar al carrito"
    primer_producto_btn.click()

    # Verificar contador del carrito
    contador = esperar_elemento(driver, (By.CLASS_NAME, "shopping_cart_badge"), timeout=10)
    assert contador is not None, "No se actualizó el contador del carrito"
    assert contador.text == "1", f"Contador incorrecto: {contador.text}"

    # Ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Verificar que el producto está en el carrito
    producto_carrito = esperar_elemento(driver, (By.CLASS_NAME, "inventory_item_name"), timeout=10)
    assert producto_carrito is not None, "No se encontró el producto en el carrito"