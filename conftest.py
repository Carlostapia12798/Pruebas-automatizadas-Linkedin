import pytest
import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
import pytest_html

# Se ejecuta para añadir un título al reporte HTML
def pytest_html_report_title(report):
    report.title = "Reporte de Pruebas Automatizadas con Selenium"

# Se ejecuta después de cada prueba para tomar capturas de pantalla
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    report.extra = getattr(report, 'extra', [])
    
    # Tomar captura de pantalla si la prueba pasa O falla
    if report.when == "call":
        try:
            # Obtener el driver del navegador de la prueba
            browser = item.funcargs['browser']
            
            # Determinar el estado de la prueba y nombrar la captura
            status = "pass" if report.passed else "fail"
            timestamp = time.strftime('%Y%m%d-%H%M%S')
            screenshot_name = f"{status}_{item.name}_{timestamp}.png"
            
            # Guardar la captura de pantalla en la carpeta 'screenshots'
            if not os.path.exists("screenshots"):
                os.makedirs("screenshots")
            
            screenshot_path = os.path.join("screenshots", screenshot_name)
            browser.save_screenshot(screenshot_path)
            
            # Añadir la captura de pantalla al reporte HTML usando el formato correcto
            report.extra.append(pytest_html.extras.image(screenshot_path))
            
            print(f"\nCaptura de pantalla ({status}) guardada en: {screenshot_path}")
        except Exception as e:
            print(f"Error al tomar captura de pantalla: {e}")

# Este fixture se encargará de inicializar y cerrar el navegador por cada sesión de pruebas.
@pytest.fixture()
def browser():
    options = ChromeOptions()
    options.add_argument("--start-maximized")
    
    # Instala el driver de Chrome si no está presente y lo configura
    service = ChromeService(ChromeDriverManager().install())
    
    driver = webdriver.Chrome(service=service, options=options)
    
    yield driver
    
    # Cierra el navegador al finalizar todas las pruebas de la sesión
    driver.quit()