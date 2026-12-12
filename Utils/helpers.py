
from pages.login_page import LoginPage


def iniciar_sesion(driver):
    """Abre SauceDemo e inicia sesión con un usuario válido."""
    LoginPage(driver).iniciar_sesion()
