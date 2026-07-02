from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from cart_page import CartPage

def test_flujo_compra_exitoso(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    # 1. Abrir la página
    login_page.open()

    # 2. Iniciar sesión
    login_page.login("standard_user", "secret_sauce")

    # 3. Validar que ingresamos a la pagina principal
    assert "inventory.html" in driver.current_url, "No se logró iniciar correctamente"

    # 4. Agregar una mochila al carrito
    inventory_page.add_backpack_to_cart()

    # 5. Comprobar que el contador del carrito es "1"
    cantidad_en_carrito = inventory_page.get_cart_count()
    assert cantidad_en_carrito == "1", f"El contador del carrito debia ser 1, pero es {cantidad_en_carrito}"

    # 6. Abrir el carrito
    inventory_page.open_shopping_cart()
    WebDriverWait(driver, 5).until(EC.url_contains("cart.html"))

    # 7. Validar que ingresamos al carrito
    assert "cart.html" in driver.current_url, "No se logro abrir el carrito"

    # 8. Presionamos Checkout
    cart_page.clic_checkout_button()

    # 9. Validamos que estemos en el checkout
    assert "checkout-step-one.html" in driver.current_url, "No se logro ejecutar el checkout"

    # 10. Llenamos los datos personales y continuamos
    cart_page.personal_data("Luffy", "Monkey", "00000000")

    # 11. Validamos que estemos en el paso 2 del checkout
    assert "checkout-step-two.html" in driver.current_url, "No se logro continuar con el checkout"

    # 12. Finalizamos la compra
    cart_page.clic_finish_button()

    # 13. Comprobar que la compra fue exitosa
    venta_exitosa = cart_page.get_complete_text()
    assert venta_exitosa == "Thank you for your order!", f"El mensaje deberia ser Thank you for your order!, pero es {venta_exitosa}"

