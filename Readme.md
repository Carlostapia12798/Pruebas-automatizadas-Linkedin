# Pruebas de Automatización de LinkedIn con Selenium (Python)

Este repositorio contiene una suite de pruebas automatizadas desarrollada en Python utilizando Selenium, diseñada para validar diversas funcionalidades en la plataforma de LinkedIn, enfocándose en las operaciones CRUD (Crear, Leer, Actualizar, Eliminar) de publicaciones y el flujo de inicio de sesión.

## 🎯 Objetivo del Proyecto

El objetivo principal de este proyecto es demostrar la capacidad de automatizar flujos de trabajo clave en una aplicación web real (LinkedIn) y asegurar la calidad del software mediante pruebas automatizadas. Se incluyen tanto "caminos felices" (Happy Path) para verificar el comportamiento esperado, como "caminos negativos" (Negative Path) para validar el manejo de errores y excepciones.

## ✨ Funcionalidades Cubiertas

Las pruebas automatizadas abarcan las siguientes funcionalidades:

1.  **Inicio de Sesión (Login)**:
    * Inicio de sesión exitoso.
    * Manejo de credenciales incorrectas.
2.  **Gestión de Publicaciones (CRUD)**:
    * **Crear**: Publicación exitosa de un nuevo post.
    * **Leer/Ver**: Verificación de que una publicación existe y es visible en el feed.
    * **Actualizar/Editar**: Modificación de una publicación existente.
    * **Eliminar**: Borrado de una publicación.

## ⚙️ Tecnologías y Herramientas

* **Python**: Lenguaje de programación principal.
* **Selenium WebDriver**: Para la automatización del navegador.
* **Pytest**: Framework de pruebas para Python.
* **python-dotenv**: Para la gestión de variables de entorno (credenciales).
* **Google Chrome / ChromeDriver**: Navegador y su controlador.

## 🚀 Configuración del Entorno

Sigue estos pasos para configurar y ejecutar el proyecto en tu máquina local:

### 1. Clona el Repositorio

```bash
git clone <URL_DE_TU_REPOSITORIO_GITHUB>
cd <NOMBRE_DE_TU_CARPETA>
```

###  Crea un Entorno Virtual (Recomendado)
```bash
python -m venv venv
# En Windows
.\venv\Scripts\activate
# En macOS/Linux
source venv/bin/activate
```

### Instala las Dependencias

```bash
pip install selenium pytest python-dotenv
```

## ▶️ Ejecución de las Pruebas

```bash
pytest
```

o  para generar el reporte HTML

```bash
pip install pytest-html
pytest --html=report.html --self-contained-html
```


Desarrollado por Carlos Tapia 👨‍💻