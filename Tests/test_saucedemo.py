from urllib.parse import urlparse
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utils.helpers import iniciar_sesion
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.product_details_page import ProductDetailsPage

def test_chrome_abre_saucedemo(driver):
    # Navega al sitio de pruebas
    driver.get("https://www.saucedemo.com/")

    # Espera hasta 10 segundos a que aparezca el campo de usuario
    usuario = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )

    # Verifica que la página sea la esperada
    assert "Swag Labs" in driver.title
    assert usuario.is_displayed()

    print("El navegador Chrome se abrió correctamente y la página de pruebas está disponible.")

def test_login_exitoso(driver):
    # 1. Abrir la página de login
   iniciar_sesion(driver)

def test_catalogo_productos(driver):
    # Inicio de sesion
    iniciar_sesion(driver)
    # 4. Validar el título de la página
    wait = WebDriverWait(driver, 10)

    titulo = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    )
    assert "/inventory.html" in driver.current_url, (
    f"No se ingresó al inventario. URL actual: {driver.current_url}"
    )

    assert titulo.text == "Products", (
    f"Título inesperado. Se esperaba 'Products' y se obtuvo '{titulo.text}'"
    )

    # 5. Comprobar que haya productos visibles
    productos = driver.find_elements(
        By.CLASS_NAME, "inventory_item"
    )

    assert len(productos) > 0, (
    "El catálogo no contiene productos visibles."
)

    # 6. Obtener el nombre y precio del primer producto
    primer_producto = productos[0]

    nombre = primer_producto.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text

    precio = primer_producto.find_element(
        By.CLASS_NAME, "inventory_item_price"
    ).text

    print(f"Primer producto: {nombre}")
    print(f"Precio: {precio}")

    # 7. Validar que el menú y el filtro estén presentes
    menu = driver.find_element(By.ID, "react-burger-menu-btn")
    filtro = driver.find_element(By.CLASS_NAME, "product_sort_container")

    assert menu.is_displayed(), "El menú no está visible"
    assert filtro.is_displayed(), "El filtro no está visible"



def test_agregar_producto_al_carrito(driver):
    # 1. Iniciar sesión
    iniciar_sesion(driver)
    # 4. Obtener el primer producto
    wait = WebDriverWait(driver, 10)
    primer_producto = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_item")
        )
    )
    assert "/inventory.html" in driver.current_url, (
    f"No se ingresó al inventario. URL actual: {driver.current_url}"
)

    nombre_producto = primer_producto.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text

    # 5. Agregar el producto al carrito
    boton_agregar = primer_producto.find_element(
        By.TAG_NAME, "button"
    )
    boton_agregar.click()

    # 6. Verificar que el contador del carrito sea 1
    contador = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )

    assert contador.text == "1", "El contador del carrito no es 1"

    # 7. Entrar al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    wait.until(EC.url_contains("/cart.html"))

    # 8. Verificar que el producto esté en el carrito
    producto_carrito = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "cart_item")
        )
    )

    nombre_carrito = producto_carrito.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text

    assert nombre_carrito == nombre_producto, (
    f"El producto del carrito ('{nombre_carrito}') no coincide "
    f"con el agregado ('{nombre_producto}')."
)

    print(f"Producto agregado correctamente: {nombre_carrito}")


def test_agregar_seis_productos_al_carrito(driver):
    iniciar_sesion(driver)
    inventario = InventoryPage(driver)

    botones_agregar = inventario.obtener_botones_agregar()
    assert len(botones_agregar) == 6, (
        f"Se esperaban 6 botones 'Add to cart' y se encontraron "
        f"{len(botones_agregar)}."
    )
    assert all(
        boton.is_displayed() and boton.text == "Add to cart"
        for boton in botones_agregar
    ), "Los 6 botones 'Add to cart' deben estar visibles."

    nombres_agregados = inventario.agregar_todos_los_productos()

    carrito = CartPage(driver)
    carrito.abrir_carrito()

    assert driver.current_url.endswith("/cart.html"), (
        f"No se abrió el carrito. URL actual: {driver.current_url}"
    )
    assert carrito.obtener_contador() == "6", (
        "El contador del carrito no muestra 6 productos."
    )

    nombres_en_carrito = carrito.obtener_nombres_productos()
    assert len(nombres_en_carrito) == 6, (
        f"Se esperaban 6 productos en el carrito y se encontraron "
        f"{len(nombres_en_carrito)}."
    )
    assert set(nombres_en_carrito) == set(nombres_agregados), (
        "Los productos del carrito no coinciden con los agregados."
    )
    print("Se confirmó que los 6 productos se agregaron correctamente al carrito.")


def test_productos_ordenados_por_precio_menor_a_mayor(driver):
    iniciar_sesion(driver)
    inventario = InventoryPage(driver)

    inventario.ordenar_por_precio_menor_a_mayor()
    precios = inventario.obtener_precios()

    assert len(precios) == 6, (
        f"Se esperaban 6 productos y se encontraron {len(precios)}."
    )
    assert precios == sorted(precios), (
        f"Los precios no están ordenados de menor a mayor: {precios}"
    )


def test_compra_dos_productos_checkout(driver):
    iniciar_sesion(driver)
    inventario = InventoryPage(driver)
    nombres_agregados = inventario.agregar_primeros_productos(2)

    carrito = CartPage(driver)
    carrito.abrir_carrito()

    assert carrito.obtener_contador() == "2", (
        "El carrito no muestra dos productos."
    )
    assert carrito.obtener_nombres_productos() == nombres_agregados, (
        "Los productos del carrito no coinciden con los agregados."
    )

    carrito.iniciar_checkout()
    assert driver.current_url.endswith("/checkout-step-one.html"), (
        f"URL inesperada para el formulario: {driver.current_url}"
    )

    checkout = CheckoutPage(driver)
    checkout.completar_datos_cliente("Lucas", "Sarfati", "1407")
    checkout.continuar_a_resumen()

    assert driver.current_url.endswith("/checkout-step-two.html"), (
        f"URL inesperada para el resumen: {driver.current_url}"
    )
    assert checkout.obtener_nombres_productos() == nombres_agregados, (
        "El resumen no contiene los dos productos seleccionados."
    )

    checkout.finalizar_compra()
    assert checkout.obtener_mensaje_confirmacion() == "Thank you for your order!"
    assert checkout.obtener_detalle_confirmacion() == (
        "Your order has been dispatched, and will arrive just as fast as "
        "the pony can get there!"
    )


def test_agregar_y_quitar_producto_desde_detalle(driver):
    iniciar_sesion(driver)
    inventario = InventoryPage(driver)
    inventario.abrir_detalle_producto("Sauce Labs Backpack")

    detalle = ProductDetailsPage(driver)
    assert driver.current_url.endswith("/inventory-item.html?id=4"), (
        f"No se abrió el detalle de la mochila. URL actual: {driver.current_url}"
    )
    assert detalle.obtener_nombre_producto() == "Sauce Labs Backpack"
    assert detalle.obtener_texto_boton_carrito() == "Add to cart"

    detalle.agregar_al_carrito()
    assert detalle.obtener_texto_boton_carrito() == "Remove"
    assert detalle.obtener_contador_carrito() == "1"

    detalle.quitar_del_carrito()
    assert detalle.obtener_texto_boton_carrito() == "Add to cart"


def test_menu_about_redirige_a_saucelabs(driver):
    iniciar_sesion(driver)
    inventario = InventoryPage(driver)

    inventario.abrir_menu_lateral()
    inventario.abrir_about()

    url_final = urlparse(driver.current_url)
    assert url_final.scheme == "https", (
        f"La página About no usa HTTPS: {driver.current_url}"
    )
    assert url_final.hostname in {"saucelabs.com", "www.saucelabs.com"}, (
        f"About redirigió a un destino inesperado: {driver.current_url}"
    )