from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    PRODUCT_NAMES = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    CONFIRMATION_HEADER = (By.CSS_SELECTOR, '[data-test="complete-header"]')
    CONFIRMATION_TEXT = (By.CSS_SELECTOR, '[data-test="complete-text"]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def completar_datos_cliente(self, nombre, apellido, codigo_postal):
        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME)).send_keys(nombre)
        self.driver.find_element(*self.LAST_NAME).send_keys(apellido)
        self.driver.find_element(*self.POSTAL_CODE).send_keys(codigo_postal)

    def continuar_a_resumen(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()
        self.wait.until(EC.url_contains("/checkout-step-two.html"))

    def obtener_nombres_productos(self):
        items = self.wait.until(
            EC.visibility_of_all_elements_located(self.PRODUCT_NAMES)
        )
        return [item.text for item in items]

    def finalizar_compra(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FINISH_BUTTON)
        ).click()
        self.wait.until(EC.url_contains("/checkout-complete.html"))

    def obtener_mensaje_confirmacion(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CONFIRMATION_HEADER)
        ).text

    def obtener_detalle_confirmacion(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CONFIRMATION_TEXT)
        ).text