from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ProductDetailsPage:
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_details_name")
    CART_BUTTON = (
        By.CSS_SELECTOR,
        'button[data-test="add-to-cart"], button[data-test="remove"]',
    )
    CART_BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_nombre_producto(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PRODUCT_NAME)
        ).text

    def obtener_texto_boton_carrito(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_BUTTON)
        ).text

    def obtener_contador_carrito(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_BADGE)
        ).text

    def agregar_al_carrito(self):
        boton = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-test="add-to-cart"]'))
        )
        boton.click()
        self.wait.until(
            EC.text_to_be_present_in_element(self.CART_BUTTON, "Remove")
        )

    def quitar_del_carrito(self):
        boton = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-test="remove"]'))
        )
        boton.click()
        self.wait.until(
            EC.text_to_be_present_in_element(self.CART_BUTTON, "Add to cart")
        )
        self.wait.until(EC.invisibility_of_element_located(self.CART_BADGE))