#  API de Gestión de Empresas

Este proyecto es una **API backend** desarrollada con **Django REST Framework** para la gestión de un sistema de empresas.  
La API provee **endpoints RESTful** que permiten realizar operaciones **CRUD** (Crear, Leer, Actualizar, Borrar) y **cambiar el estado** de las empresas.

---

##  Tecnologías Utilizadas

| Tecnología             | Descripción                                   |
|----------------------|-----------------------------------------------|
| **Python 3.10+**     | Lenguaje de programación principal            |
| **Django 5.2.5**     | Framework web de alto nivel para el backend   |
| **Django REST Framework 3.16.1** | Toolkit flexible para construir APIs web |
| **SQLite**           | Base de datos utilizada para el desarrollo    |
| **Gunicorn**         | Servidor WSGI para el despliegue en producción |
| **Whitenoise**       | Servir archivos estáticos de forma eficiente |
| **django-cors-headers** | Manejo de políticas **CORS**               |

---

## 🗄 Modelo de Datos

El sistema se basa en un modelo de datos simple para la entidad **Empresa** (*Task* en el código):

| Campo       | Tipo          | Descripción                               |
|------------|--------------|-----------------------------------------|
| **marca**  | CharField    | Nombre de la marca o empresa            |
| **titular** | CharField   | Nombre del titular de la empresa        |
| **state**  | BooleanField | Estado de la empresa (**activo/inactivo**) |
| **created_at** | DateTimeField | Fecha y hora de creación (automática) |

---

##  Prerrequisitos

Antes de comenzar, asegúrate de tener instalado:

- **Python 3.10** o superior  
- **pip** (gestor de paquetes de Python)

---

##  Instalación y Ejecución Local

Sigue los pasos para correr el proyecto en tu entorno local:

### 1 Clona el repositorio
```bash
git clone [URL_DEL_REPOSITORIO]
cd [NOMBRE_DEL_DIRECTORIO]

