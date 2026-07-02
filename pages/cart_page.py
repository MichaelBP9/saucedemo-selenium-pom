from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver

        # Localizadores del carrito
        # Botón del checkout
        self.checkout_button = (By.ID, "checkout")
        # Nombre
        self.first_name_input = (By.ID, 'first-name')
        # Apellido
        self.last_name_input = (By.ID, 'last-name')
        # Código postal
        self.postal_code_input = (By.ID, 'postal-code')
        # Botón continuar
        self.continue_button = (By.ID, 'continue')
        # Botón de finalizar
        self.finish_button = (By.ID, 'finish')
        # Mensaje de compra exitosa
        self.complete_header = (By.CLASS_NAME, "complete-header")

    def personal_data(self, first_name, last_name, postal_code):
        # Lena los datos personales y presiona el botón continuar
        self.driver.find_element(*self.first_name_input).send_keys(first_name)
        self.driver.find_element(*self.last_name_input).send_keys(last_name)
        self.driver.find_element(*self.postal_code_input).send_keys(postal_code)
        self.driver.find_element(*self.continue_button).click()

    def clic_checkout_button(self):
        # Hace clic en el botón checkout
        self.driver.find_element(*self.checkout_button).click()

    def clic_finish_button(self):
        # Hace clic en el botón finish
        self.driver.find_element(*self.finish_button).click()

    def get_complete_text(self ):
        # Recupera el valor del mensaje final
        return self.driver.find_element(*self.complete_header).text

