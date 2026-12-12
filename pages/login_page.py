from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    URL = "https://www.saucedemo.com/"
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir(self):
        self.driver.get(self.URL)
        self.obtener_campo_usuario()

    def obtener_campo_usuario(self):
        return self.wait.until(EC.visibility_of_element_located(self.USERNAME))

    def obtener_campo_password(self):
        return self.wait.until(EC.visibility_of_element_located(self.PASSWORD))

    def obtener_titulo(self):
        return self.driver.title

    def usuario_visible(self):
        return self.obtener_campo_usuario().is_displayed()

    def iniciar_sesion(self, usuario="standard_user", password="secret_sauce"):
        self.abrir()
        self.obtener_campo_usuario().send_keys(usuario)
        self.obtener_campo_password().send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
        self.wait.until(EC.url_contains("/inventory.html"))

    def esta_en_catalogo(self):
        return self.driver.current_url.endswith("/inventory.html")