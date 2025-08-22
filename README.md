Descripción del Proyecto

Este proyecto es una API backend desarrollada con Django REST Framework para la gestión de un sistema de empresas. La API provee endpoints RESTful que permiten realizar operaciones CRUD (Crear, Leer, Actualizar, Borrar) y cambiar el estado de las empresas.

Tecnologías Utilizadas

El proyecto está construido con las siguientes tecnologías:

Python 3.10+: Lenguaje de programación principal.

Django 5.2.5: Framework web de alto nivel para el backend.

Django REST Framework 3.16.1: Toolkit flexible para construir APIs web.

SQLite: Base de datos utilizada para el desarrollo.

Gunicorn: Servidor WSGI para el despliegue en producción.

Whitenoise: Para servir los archivos estáticos de forma eficiente.

django-cors-headers: Para manejar las políticas de CORS (Cross-Origin Resource Sharing).

Modelo de Datos
El sistema se basa en un modelo de datos simple para la entidad Task (Empresa), que incluye los siguientes campos:

marca (CharField): Nombre de la marca o empresa.

titular (CharField): Nombre del titular de la empresa.

state (BooleanField): Representa el estado de la empresa (activo/inactivo).

created_at (DateTimeField): Fecha y hora de creación de la empresa (se genera automáticamente).

Endpoints de la API
La API expone los siguientes endpoints para interactuar con los datos de las empresas:

Método HTTP	Endpoint	Descripción
GET	/api/tasks/	Obtiene la lista de todas las empresas.
POST	/api/tasks/	Crea una nueva empresa.
GET	/api/tasks/{id}/	Obtiene los detalles de una empresa específica por su id.
PUT	/api/tasks/{id}/	Actualiza una empresa existente por su id.
DELETE	/api/tasks/{id}/	Elimina una empresa por su id.
POST	/api/tasks/{id}/activa/	Cambia el estado (activo/inactivo) de una empresa específica.

Exportar a Hojas de cálculo
Cómo Correr el Proyecto
Para configurar y ejecutar el proyecto localmente, sigue estos pasos:

Clona el repositorio.

Instala las dependencias necesarias con pip:

Bash

pip install -r requirements.txt
Inicia el servidor de desarrollo de Django:

Bash

python manage.py runserver
La API estará disponible en http://127.0.0.1:8000/.

Despliegue en Producción
El proyecto se encuentra desplegado en la siguiente URL:

URL de la API: https://backend-prueba-1-eln5.onrender.com
