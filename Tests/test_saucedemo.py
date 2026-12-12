from urllib.parse import urlparse
from Utils.helpers import iniciar_sesion
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.product_details_page import ProductDetailsPage

def test_chrome_abre_saucedemo(driver):
    login = LoginPage(driver)
    login.abrir()

    assert "Swag Labs" in login.obtener_titulo()
    assert login.usuario_visible()

    print("El navegador Chrome se abrió correctamente y la página de pruebas está disponible.")

def test_login_exitoso(driver):
    iniciar_sesion(driver)
    assert LoginPage(driver).esta_en_catalogo()

def test_catalogo_productos(driver):
    iniciar_sesion(driver)
    inventario = InventoryPage(driver)

    assert "/inventory.html" in driver.current_url, (
        f"No se ingresó al inventario. URL actual: {driver.current_url}"
    )
    assert inventario.obtener_titulo_catalogo() == "Products"
    assert inventario.obtener_cantidad_productos() > 0, (
        "El catálogo no contiene productos."
    )

    nombre, precio = inventario.obtener_datos_primer_producto()

    print(f"Primer producto: {nombre}")
    print(f"Precio: {precio}")

    assert inventario.controles_catalogo_visibles(), (
        "El menú o el filtro del catálogo no están visibles."
    )



def test_agregar_producto_al_carrito(driver):
    iniciar_sesion(driver)
    inventario = InventoryPage(driver)
    nombre_producto = inventario.agregar_primer_producto()

    carrito = CartPage(driver)
    assert carrito.obtener_contador() == "1"
    carrito.abrir_carrito()
    assert carrito.obtener_nombres_productos() == [nombre_producto]

    print(f"Producto agregado correctamente: {nombre_producto}")


def test_agregar_seis_productos_al_carrito(driver):
    iniciar_sesion(driver)
    inventario = InventoryPage(driver)

    assert inventario.obtener_cantidad_botones_agregar() == 6, (
        "Se esperaban 6 botones 'Add to cart'."
    )
    assert inventario.botones_agregar_visibles_con_texto("Add to cart"), (
        "Los 6 botones 'Add to cart' deben estar visibles."
    )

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