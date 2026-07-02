from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.saucedemo.com/"

        # Localizadores
        # Usuario
        self.username_input = (By.ID, "user-name")
        # Contraseña
        self.password_input = (By.ID, "password")
        # Botón de login
        self.login_button = (By.ID, "login-button")

    def open(self):
        # Abre la pagina web
        self.driver.get(self.url)

    def login(self, username, password):
        # Llena los datos y hace clic en login
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_button).click()