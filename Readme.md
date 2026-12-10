# Pre-entrega - Automation Testing

## Descripción

Proyecto de automatización de pruebas funcionales para el sitio [SauceDemo](https://www.saucedemo.com/), desarrollado con Python, Selenium WebDriver y Pytest.

El objetivo es validar funcionalidades principales del sitio mediante pruebas automatizadas de interfaz de usuario.

## Tecnologías utilizadas

- Python
- Selenium WebDriver
- Pytest
- pytest-html
- Google Chrome

## Casos de prueba implementados

1. **Apertura de SauceDemo** (`test_chrome_abre_saucedemo`): comprueba que cargue el sitio, que el título corresponda a Swag Labs y que el campo de usuario esté visible.
2. **Inicio de sesión** (`test_login_exitoso`): inicia sesión con las credenciales de prueba y valida el acceso al catálogo.
3. **Catálogo de productos** (`test_catalogo_productos`): verifica el título, la presencia de productos y los controles del menú y del filtro; también consulta el nombre y el precio de un producto.
4. **Agregar un producto al carrito** (`test_agregar_producto_al_carrito`): agrega un producto, valida el contador y confirma que aparezca en el carrito.
5. **Agregar los seis productos** (`test_agregar_seis_productos_al_carrito`): valida los botones de los productos, agrega todo el catálogo y comprueba que los seis artículos aparezcan en el carrito.
6. **Ordenar por precio ascendente** (`test_productos_ordenados_por_precio_menor_a_mayor`): selecciona el filtro de menor a mayor y comprueba que los precios queden ordenados.
7. **Completar una compra** (`test_compra_dos_productos_checkout`): agrega dos productos, verifica el carrito, completa los datos del cliente, valida el resumen y confirma el mensaje final del pedido.
8. **Agregar y quitar desde el detalle** (`test_agregar_y_quitar_producto_desde_detalle`): abre el detalle de Sauce Labs Backpack, agrega el artículo y luego lo quita, verificando el botón y el contador del carrito en cada estado.
9. **Enlace About** (`test_menu_about_redirige_a_saucelabs`): abre el menú lateral, selecciona About y comprueba que redirija al sitio HTTPS de Sauce Labs.

## Requisitos previos

- Python instalado.
- Google Chrome instalado.
- Git, para clonar el repositorio si corresponde.

## Instalación

Clonar el repositorio y entrar en la carpeta del proyecto.

```bash
git clone https://github.com/Lucassarfati1/Pre-entrega-automation-testing-lucas-sarfati.git
cd Pre-entrega-automation-testing-lucas-sarfati
python -m pytest Tests/ -v -s --html=report.html --self-contained-html
```

Crear y activar un entorno virtual.

En Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución de las pruebas

Ejecutar todos los casos de prueba:

```bash
python -m pytest Tests/ -v -s
```

## Reportes

El proyecto contempla la generación de reportes HTML para consultar los resultados de la ejecución de las pruebas.

## Autor

Lucas Sarfati