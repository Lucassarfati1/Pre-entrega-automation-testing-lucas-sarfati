from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)

    def obtener_campo_usuario(self):
        return self.wait.until(EC.visibility_of_element_located(self.USERNAME))

    def obtener_campo_password(self):
        return self.wait.until(EC.visibility_of_element_located(self.PASSWORD))