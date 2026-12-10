from decimal import Decimal
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, 'button[data-test^="add-to-cart"]')
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_CONTAINER = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    ABOUT_LINK = (By.ID, "about_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_botones_agregar(self):
        return self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)

    def abrir_menu_lateral(self):
        self.wait.until(EC.element_to_be_clickable(self.MENU_BUTTON)).click()
        self.wait.until(EC.visibility_of_element_located(self.ABOUT_LINK))

    def abrir_about(self):
        self.wait.until(EC.element_to_be_clickable(self.ABOUT_LINK)).click()
        self.wait.until(EC.url_contains("saucelabs.com"))

    def abrir_detalle_producto(self, nombre):
        items = self.wait.until(
            EC.presence_of_all_elements_located(self.INVENTORY_ITEMS)
        )
        for item in items:
            nombre_producto = item.find_element(*self.PRODUCT_NAME)
            if nombre_producto.text == nombre:
                nombre_producto.click()
                self.wait.until(EC.url_contains("/inventory-item.html"))
                return

        raise AssertionError(f"No se encontró el producto '{nombre}' en el catálogo.")

    def agregar_primeros_productos(self, cantidad):
        self.wait.until(
            lambda driver: len(driver.find_elements(*self.INVENTORY_ITEMS)) >= cantidad
        )
        nombres = []

        for indice in range(cantidad):
            items = self.driver.find_elements(*self.INVENTORY_ITEMS)
            producto = items[indice]
            nombres.append(producto.find_element(*self.PRODUCT_NAME).text)
            producto.find_element(*self.ADD_TO_CART_BUTTONS).click()
            self.wait.until(
                lambda driver: driver.find_element(*self.CART_BADGE).text
                == str(indice + 1)
            )

        return nombres

    def ordenar_por_precio_menor_a_mayor(self):
        selector = self.wait.until(
            EC.element_to_be_clickable(self.SORT_CONTAINER)
        )
        Select(selector).select_by_value("lohi")

    def obtener_precios(self):
        self.wait.until(
            lambda driver: len(driver.find_elements(*self.PRODUCT_PRICES)) == 6
        )
        elementos = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [Decimal(elemento.text.replace("$", "")) for elemento in elementos]

    def agregar_todos_los_productos(self):
        items = self.driver.find_elements(*self.INVENTORY_ITEMS)
        nombres = [item.find_element(*self.PRODUCT_NAME).text for item in items]

        for cantidad_esperada in range(1, len(items) + 1):
            boton = self.wait.until(
                lambda driver: (
                    botones := driver.find_elements(*self.ADD_TO_CART_BUTTONS)
                ) and botones[0]
            )
            boton.click()
            self.wait.until(
                lambda driver: driver.find_element(*self.CART_BADGE).text
                == str(cantidad_esperada)
            )

        return nombres