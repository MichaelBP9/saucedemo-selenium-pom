import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    # Configuración del navegador
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--incognito")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    options.add_experimental_option("prefs", prefs)
    driver_path = ChromeDriverManager().install()
    service = Service(executable_path=driver_path)

    mi_driver = webdriver.Chrome(service=service, options=options)

    yield mi_driver

    # Cerrar el navegador pase lo que pase
    mi_driver.quit()