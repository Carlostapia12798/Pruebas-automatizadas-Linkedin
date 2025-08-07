import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from dotenv import load_dotenv
import os

load_dotenv()  # Carga las variables del archivo .env

usuario = os.getenv("LINKEDIN_USER")
contraseña = os.getenv("LINKEDIN_PASS")
usuario_incorrecto = "usuario_invalido@test.com"
contraseña_incorrecta = "contraseña_invalida"


"""  Camino feliz  """
def test_login(browser):
    
    # ir a la página de inicio de sesión de LinkedIn
    browser.get("https://www.linkedin.com/login")
    print("Página cargada")
    
    # esperar a que el campo de correo electrónico esté presente
    email = WebDriverWait(browser, 10).until(   # espera hasta 10 segundos
        EC.presence_of_element_located((By.ID, "username")) # localizar el campo de correo electrónico por ID
    )
    
    # ingresar el correo electrónico
    email.send_keys(usuario)
    print("Correo electrónico ingresado")
    
    # ingresar la contraseña
    password = browser.find_element(By.ID, "password")  # localizar el campo de contraseña por ID
    password.send_keys(contraseña)
    
    # hacer clic en el botón de inicio de sesión
    login_button = browser.find_element(By.XPATH, "//button[@type='submit']")
    login_button.click()
    print("Botón de inicio de sesión presionado")
    
    # esperar a que la página de inicio se cargue
    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.ID, "global-nav"))  # esperar a que el elemento de navegación global esté presente
    )
    
    # verificar que el inicio de sesión fue exitoso
    assert "LinkedIn" in browser.title, "El inicio de sesión falló, título de la página no contiene 'LinkedIn'" # verificar el título de la página
    print("Título de página verificado. Prueba de camino feliz exitosa.")

"""Prueba negativa: el usuario intenta iniciar sesión con credenciales incorrectas."""
def test_login_incorrecto(browser):
    browser.get("https://www.linkedin.com/login")
    print("Página de login cargada para prueba negativa")

    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.ID, "username"))).send_keys(usuario_incorrecto)
    browser.find_element(By.ID, "password").send_keys(contraseña_incorrecta)
    browser.find_element(By.XPATH, "//button[@type='submit']").click()
    print("Credenciales incorrectas ingresadas, intentando iniciar sesión...")

    try:
        # Esperar a que el mensaje de error sea visible..
        error_message_element = WebDriverWait(browser, 10).until(
            EC.visibility_of_element_located((By.ID, "error-for-password"))
        )
        error_message = error_message_element.text
        print(f"Mensaje de error encontrado: '{error_message}'")
        assert "Wrong email or password" in error_message or "Correo electrónico o contraseña incorrectos" in error_message
        print("Prueba negativa de login exitosa: El mensaje de error esperado apareció.")
    except TimeoutException:
        pytest.fail("La prueba negativa de login falló. No se encontró el mensaje de error esperado.")