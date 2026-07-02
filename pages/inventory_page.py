from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

        # Localizadores de la pagina de inventario
        # Botón de la mochila (agregar al carrito)
        self.add_backpack_button = (By.ID, "add-to-cart-sauce-labs-backpack")
        # Contador de articulos en el carrito
        self.shopping_cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
        # Botón del carrito
        self.shopping_cart_container = (By.CLASS_NAME, "shopping_cart_link")

    def add_backpack_to_cart(self):
        # Buscar el botón para agregar la mochila y le hace clic
        self.driver.find_element(*self.add_backpack_button).click()

    def get_cart_count(self):
        # Recuperar el valor del contador del carrito
        return self.driver.find_element(*self.shopping_cart_badge).text

    def open_shopping_cart(self):
        # Busca el botón del carrito y le hace clic
        self.driver.find_element(*self.shopping_cart_container).click()
