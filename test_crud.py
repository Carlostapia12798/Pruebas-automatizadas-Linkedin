import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from dotenv import load_dotenv
import os
import time # Necesario para generar timestamps únicos

# Carga las variables de entorno del archivo .env
load_dotenv()

# Variables de configuración 
usuario = os.getenv("LINKEDIN_USER")
contraseña = os.getenv("LINKEDIN_PASS")

content = "Este es un post de prueba en LinkedIn"
edit_content = "Este es un post editado de prueba en LinkedIn"
blank_content = ""

# --- Funciones Auxiliares ---
def generate_unique_content(prefix):
    """Genera un contenido de post único añadiendo un timestamp."""
    return f"{prefix} - {int(time.time())}"

def login(browser, user, pwd):
    """Realiza el proceso de login en LinkedIn."""
    browser.get("https://www.linkedin.com/login")
    WebDriverWait(browser, 15).until(EC.presence_of_element_located((By.ID, "username"))).send_keys(user)
    browser.find_element(By.ID, "password").send_keys(pwd)
    browser.find_element(By.XPATH, "//button[@type='submit']").click()
    WebDriverWait(browser, 15).until(EC.presence_of_element_located((By.ID, "global-nav")))
    print("Login exitoso.")

def create_linkedin_post(browser, post_text):
    """Crea una publicación en LinkedIn con el texto dado."""
    # Esperar y hacer clic en el botón "Crear publicación"
    start_post_button = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[.//strong[text()='Crear publicación']]"))
    )
    start_post_button.click()
    print("Botón 'Crear publicación' presionado.")
        
    # Esperar a que el campo de creación de publicaciones esté presente y enviar el texto
    post_field = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[@role='textbox']"))
    )
    post_field.send_keys(post_text)
        
    # Hacer clic en el botón "Publicar"
    post_button = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Publicar']]"))
    )
    post_button.click()
    print(f"Botón 'Publicar' presionado para el post: '{post_text}'.")
        
    # Verificar que se regresó a la página principal del feed
    WebDriverWait(browser, 10).until(EC.url_contains("feed"))
    assert "feed" in browser.current_url
    print("Post creado y verificación de publicación exitosa: se regresó al feed.")
    
    # Retorna el texto del post creado, por si se necesita para búsquedas futuras dentro de la misma prueba.
    return post_text

""" Pruebas de Camino Feliz """
def test_create_post(browser):
    """Prueba: Crea una publicación exitosamente."""
    login(browser, usuario, contraseña)
    # Genera contenido único para esta prueba
    current_post_content = generate_unique_content(content)
    create_linkedin_post(browser, current_post_content)

def test_view_post(browser):
    """Prueba: Verifica la visibilidad de una publicación creada."""
    login(browser, usuario, contraseña)
    
    current_post_content = generate_unique_content(content)
    create_linkedin_post(browser, current_post_content)
    
    # Navegar directamente a la URL de actividad reciente del perfil para encontrar la publicación
    browser.get("https://www.linkedin.com/in/carlosjtapia12/recent-activity/all/")
    print("Navegando al feed de Toda la actividad para ver publicación.")
    
    try:
        # Localizador de XPath para el contenedor del post
        post_container_xpath = f"//span[contains(text(), '{current_post_content}')]/ancestor::div[contains(@class, 'feed-shared-update-v2')]"
        
        # Esperar a que la publicación aparezca en el feed
        post = WebDriverWait(browser, 20).until(
            EC.presence_of_element_located((By.XPATH, post_container_xpath))
        )
        print("Publicación encontrada para visualización.")
        
        # Verificar que el contenido de la publicación sea visible
        assert current_post_content in post.text
        print("Contenido de la publicación verificado correctamente.")
        
    except TimeoutException:
        print("Error: No se pudo encontrar la publicación para visualización en el tiempo de espera.")
        pytest.fail("No se pudo encontrar la publicación para verla.")
    except NoSuchElementException:
        print("Error: El elemento de la publicación no se encontró después del tiempo de espera.")
        pytest.fail("El elemento de la publicación no se encontró para verla.")

def test_edit_post(browser):
    """Prueba: Edita una publicación existente."""
    login(browser, usuario, contraseña)
    
    original_post_content = generate_unique_content(content)
    create_linkedin_post(browser, original_post_content)

    # Genera el contenido editado único para esta prueba
    edited_post_content = generate_unique_content(edit_content)

    # Navegar al feed del perfil para encontrar la publicación original
    browser.get("https://www.linkedin.com/in/carlosjtapia12/recent-activity/all/")
    print("Navegando al feed de Toda la actividad para editar publicación.")

    try:
        # Localizar el contenedor del post original
        post_container_xpath = f"//div[contains(@class, 'feed-shared-update-v2')][.//span[contains(text(), '{original_post_content}')]]"
        post_container = WebDriverWait(browser, 20).until(
            EC.presence_of_element_located((By.XPATH, post_container_xpath))
        )
        print("Publicación original encontrada para edición.")
        
        # Hacer clic en el botón de "Más acciones" (tres puntos)
        three_dots = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label^='Abrir el menú de controles para la publicación']"))
        )
        three_dots.click()
        print("Botón 'Más acciones' presionado.")
        
        # Busca y haz clic en la opción "Editar publicación"
        edit_option = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//*[text()='Editar publicación']"))
        )
        edit_option.click()
        print("Opción 'Editar publicación' seleccionada.")
        
        # Esperar a que el campo de creación de publicaciones esté presente
        post_field = WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='textbox']"))
        )
        
        # Limpiar el contenido anterior y ingresar el nuevo contenido
        post_field.clear()
        post_field.send_keys(edited_post_content)
        print("Contenido de la publicación modificado.")
        
        # Buscar y hacer clic en el botón "Guardar" para guardar los cambios
        save_button = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Guardar')]"))
        )
        save_button.click()
        print("Botón 'Guardar' presionado para guardar los cambios.")

        # Verificar que la publicación ahora contiene el texto editado
        edited_post_xpath = f"//div[contains(@class, 'feed-shared-update-v2')][.//span[contains(text(), '{edited_post_content}')]]"
        WebDriverWait(browser, 20).until(
            EC.presence_of_element_located((By.XPATH, edited_post_xpath))
        )
        print("Publicación editada exitosamente. El nuevo contenido está visible.")
        assert True
        
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Error: No se pudo editar la publicación. Detalles: {e}")
        pytest.fail(f"No se pudo encontrar o editar la publicación: {e}")

def test_delete_post(browser):
    """Prueba: Elimina una publicación existente."""
    login(browser, usuario, contraseña)
    
    current_post_content = generate_unique_content(content)
    create_linkedin_post(browser, current_post_content)
    
    # Navegar al feed del perfil para encontrar la publicación
    browser.get("https://www.linkedin.com/in/carlosjtapia12/recent-activity/all/")
    print("Navegando al feed de Toda la actividad para eliminar publicación.")
    
    try:
        # Localizar el contenedor del post
        post_container_xpath = f"//div[contains(@class, 'feed-shared-update-v2')][.//span[contains(text(), '{current_post_content}')]]"
        post_container = WebDriverWait(browser, 20).until(
            EC.presence_of_element_located((By.XPATH, post_container_xpath))
        )
        print("Publicación encontrada para eliminación.")
        
        # Hacer clic en el botón de "Más acciones" (tres puntos)
        three_dots = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label^='Abrir el menú de controles para la publicación']"))
        )
        three_dots.click()
        print("Botón 'Más acciones' presionado.")
                        
        # Busca un elemento que contenga el texto "Eliminar publicación"
        delete_option = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//*[text()='Eliminar publicación']"))
        )
        delete_option.click()
        print("Opción 'Eliminar publicación' seleccionada.")
                        
        # Confirmar la eliminación
        confirm_button = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='Eliminar']"))
        )
        confirm_button.click()
        print("Botón de confirmación de eliminación presionado.")
        
        # Verificamos la aparición del mensaje de éxito (o que el post ya no esté visible)
        success_message = WebDriverWait(browser, 15).until(
            EC.visibility_of_element_located((By.XPATH, "//*[text()='Publicación eliminada']"))
        )
        print("Mensaje de eliminación exitosa encontrado.")
        assert True
        
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Error: No se pudo encontrar o eliminar la publicación. Detalles: {e}")
        pytest.fail(f"No se pudo encontrar o eliminar la publicación: {e}")

""" Pruebas de Camino Negativo  """  
def test_create_post_negativo(browser):
    """Prueba negativa: Intenta crear una publicación con un campo de texto vacío."""
    login(browser, usuario, contraseña)

    # Iniciar el proceso de creación de publicación
    start_post_button = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[.//strong[text()='Crear publicación']]"))
    )
    start_post_button.click()
    print("Botón 'Crear publicación' presionado.")
    
    # El campo de texto de la publicación se deja vacío intencionalmente
    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[@role='textbox']"))
    )
    
    # Verificar que el botón "Publicar" esté deshabilitado.
    # Si es clickable, la prueba falla 
    try:
        post_button = WebDriverWait(browser, 5).until(
            EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Publicar']]"))
        )
        pytest.fail("El botón 'Publicar' está habilitado con un campo de texto vacío (ERROR).")
    except TimeoutException:
        print("El botón 'Publicar' está correctamente deshabilitado (ÉXITO de prueba negativa).")
        assert True 

def test_edit_post_negativo(browser):
    """Prueba negativa: Intenta guardar una publicación editada con el campo de texto vacío."""
    login(browser, usuario, contraseña)
    
    original_post_content = generate_unique_content(content)
    create_linkedin_post(browser, original_post_content)

    # Navegar al feed del perfil para encontrar la publicación original
    browser.get("https://www.linkedin.com/in/carlosjtapia12/recent-activity/all/")
    print("Navegando al feed de Toda la actividad para edición negativa.")

    try:
        # Localizar el contenedor del post original
        post_container_xpath = f"//div[contains(@class, 'feed-shared-update-v2')][.//span[contains(text(), '{original_post_content}')]]"
        post_container = WebDriverWait(browser, 20).until(
            EC.presence_of_element_located((By.XPATH, post_container_xpath))
        )
        print("Publicación original encontrada para edición negativa.")
        
        # Hacer clic en el botón de "Más acciones"
        three_dots = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label^='Abrir el menú de controles para la publicación']"))
        )
        three_dots.click()
        print("Botón 'Más acciones' presionado.")
        
        # Clic en "Editar publicación"
        edit_option = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//*[text()='Editar publicación']"))
        )
        edit_option.click()
        print("Opción 'Editar publicación' seleccionada.")
        
        # Borrar el contenido del campo de texto
        post_field = WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='textbox']"))
        )
        post_field.clear()
        
        # Verificar que el botón "Guardar" esté deshabilitado.
        # Si es clickable, la prueba falla (comportamiento incorrecto)
        try:
            save_button = WebDriverWait(browser, 5).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Guardar')]"))
            )
            pytest.fail("El botón 'Guardar' está habilitado con un campo de texto vacío (ERROR).")
        except TimeoutException:
            print("El botón 'Guardar' está correctamente deshabilitado (ÉXITO de prueba negativa).")
            assert True
            
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Error: No se pudo encontrar la publicación para editar. Detalles: {e}")
        pytest.fail(f"No se pudo encontrar la publicación para la prueba de edición negativa: {e}")

def test_delete_post_negativo_cancelar(browser):
    """Prueba negativa: Intenta eliminar una publicación y luego cancela la acción."""
    login(browser, usuario, contraseña)
    
    current_post_content = generate_unique_content(content)
    create_linkedin_post(browser, current_post_content)
    
    # Navegar al feed del perfil para encontrar la publicación
    browser.get("https://www.linkedin.com/in/carlosjtapia12/recent-activity/all/")
    print("Navegando al feed de Toda la actividad para cancelar eliminación.")
    
    try:
        # Localizar el contenedor del post
        post_container_xpath = f"//div[contains(@class, 'feed-shared-update-v2')][.//span[contains(text(), '{current_post_content}')]]"
        post_container = WebDriverWait(browser, 20).until(
            EC.presence_of_element_located((By.XPATH, post_container_xpath))
        )
        print("Publicación encontrada para cancelación de eliminación.")
        
        # Hacer clic en el botón de "Más acciones"
        three_dots = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label^='Abrir el menú de controles para la publicación']"))
        )
        three_dots.click()
        print("Botón 'Más acciones' presionado.")
                        
        # Busca un elemento que contenga el texto "Eliminar publicación"
        delete_option = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//*[text()='Eliminar publicación']"))
        )
        delete_option.click()
        print("Opción 'Eliminar publicación' seleccionada.")
                        
        # Cancelar la eliminación
        cancel_button = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='Cancelar']"))
        )
        cancel_button.click()
        print("Botón 'Cancelar' presionado para abortar la eliminación.")
        
        # Verificar que la publicación siga visible
        WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.XPATH, post_container_xpath))
        )
        print("La publicación sigue visible después de cancelar. (ÉXITO de prueba negativa).")
        assert True
        
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Error: No se pudo completar la prueba de cancelación de eliminación. Detalles: {e}")
        pytest.fail(f"No se pudo encontrar o la publicación se eliminó inesperadamente: {e}")