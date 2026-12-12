# SauceDemo UI Tests

Pruebas funcionales de interfaz para SauceDemo con Python, Selenium y Pytest.

## Cobertura

| Flujo | Test | Checks principales |
|---|---|---|
| Acceso | `test_chrome_abre_saucedemo` | Sitio cargado, título Swag Labs y campo de usuario visible. |
| Acceso | `test_login_exitoso` | Login válido y llegada al catálogo. |
| Catálogo | `test_catalogo_productos` | Título Products, productos presentes, primer nombre/precio, menú y filtro visibles. |
| Carrito | `test_agregar_producto_al_carrito` | Primer artículo agregado, contador 1 y artículo presente en el carrito. |
| Carrito | `test_agregar_seis_productos_al_carrito` | Seis botones disponibles, seis artículos agregados y mismos productos en el carrito. |
| Catálogo | `test_productos_ordenados_por_precio_menor_a_mayor` | Filtro de precio ascendente y precios ordenados. |
| Checkout | `test_compra_dos_productos_checkout` | Dos productos, formulario, resumen, finalización y confirmación de compra. |
| Detalle | `test_agregar_y_quitar_producto_desde_detalle` | Detalle de Sauce Labs Backpack; botón y contador al agregar y quitar. |
| Navegación | `test_menu_about_redirige_a_saucelabs` | Menú lateral y redirección HTTPS al dominio Sauce Labs. |
| API | `test_obtener_post_por_id` | Estado HTTP y datos del post 1. |
| API | `test_listar_posts_filtrados_por_usuario` | Respuesta de posts filtrada por usuario 1. |
| API | `test_obtener_usuario_por_id` | Datos básicos del usuario 1. |

Los tests de API usan JSONPlaceholder y requieren conexión a internet; no necesitan clave ni dependencias adicionales.

## Requisitos

- Python instalado.
- Google Chrome instalado.

## Instalación

Desde la carpeta del proyecto, en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Ejecutar y generar reporte

```powershell
python -m pytest Tests/ -v -s --html=report.html --self-contained-html
```

El reporte [report.html](report.html) muestra el resultado, duración y detalles de cada test. Se genera en la raíz del proyecto.