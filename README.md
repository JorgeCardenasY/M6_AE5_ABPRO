# 🚀 Proyecto: Plataforma de Gestión de Eventos "Eventos Arica"

Bienvenido a nuestro proyecto de gestión de eventos!. 👋 Esta es una aplicación web desarrollada en **Django** que simula una plataforma donde los usuarios pueden ver, crear y administrar eventos en la ciudad de Arica.

Este proyecto fue diseñado como un ejercicio práctico para aplicar y entender conceptos clave del desarrollo web con Django, especialmente su potente sistema de autenticación y permisos.

---

## ✨ Características Principales

-   **Gestión de Usuarios:** Sistema completo para que los usuarios puedan registrarse, iniciar sesión y cerrar sesión de forma segura.
-   **Operaciones CRUD de Eventos:** Los usuarios con los permisos adecuados pueden Crear, Leer, Actualizar y Eliminar (CRUD) eventos en la plataforma.
-   **Sistema de Roles y Permisos:** ¡No todos los usuarios son iguales! La plataforma distingue entre tres roles principales:
    -   👤 **Administradores:** Tienen control total. Pueden gestionar todos los eventos y usuarios.
    -   🧑‍💼 **Organizadores:** Pueden crear y modificar sus propios eventos.
    -   🙋 **Asistentes:** Pueden ver los eventos y registrarse en ellos.
-   **Registro de Asistencia:** Los usuarios pueden inscribirse en los eventos que les interesen y cancelar su asistencia.
-   **Interfaz Amigable:** Se usa **Bootstrap** para que la plataforma se vea moderna y sea fácil de usar.

---

## 🔧 Stack Tecnológico

-   **Backend:** Python 3 con el framework Django.
-   **Frontend:** HTML5, CSS3 y Bootstrap 5.
-   **Base de Datos:** SQLite 3 (la base de datos por defecto de Django, ideal para desarrollo).

---

## ⚙️ Guía de Instalación y Puesta en Marcha

Si gusta ejecutar este proyecto en su máquina local, sólo sigue estos pasos:

### 1. Pre-requisitos

Asegúrese de tener **Python 3** instalado en tu sistema.

### 2. Clonar y Preparar el Entorno

Primero, clone este repositorio. Luego, es una muy buena práctica usar un **entorno virtual**. ¿Por qué? Porque aísla las dependencias de este proyecto de otros que tengas en tu compu, evitando conflictos.

```bash
# Navega a la raíz del proyecto
cd /ruta/a/M6_AE5_ABPRO

# Cree un entorno virtual (la carpeta se llamará 'venv')
python -m venv venv

# Active el entorno virtual
# En Linux/macOS:
source venv/bin/activate
# En Windows:
# .\venv\Scripts\activate
```

### 3. Instalar Dependencias

Con el entorno activado, instale todas las librerías que el proyecto necesita. Están listadas en el archivo `requirements.txt`.

```bash
pip install -r requirements.txt
```

### 4. Configurar la Base de Datos

Los modelos de Django (las clases en `models.py`) necesitan ser "traducidos" a tablas en la base de datos. Para eso, usamos las migraciones.

```bash
# Navegue a la carpeta de la aplicación Django
cd eventos_arica

# Ejecute las migraciones para crear las tablas
python manage.py migrate
```

### 5. Crear un Superusuario

Para acceder al panel de administración de Django, necesita un usuario con permisos totales.

```bash
python manage.py createsuperuser
```

Siga las instrucciones para crear su nombre de usuario, correo y contraseña.

### 6. ¡Lanzar el Cohete! 🚀

¡Todo listo! Ahora óolo inicie el servidor de desarrollo.

```bash
python manage.py runserver
```

Abre su navegador y ve a `http://127.0.0.1:8000/` para ver la aplicación en acción.

---

## 🔑 Autenticación y Roles: ¿Cómo funciona?

Esta es una de las partes más interesantes del proyecto. Se usa el **Modelo Auth de Django** (`django.contrib.auth`), que nos da casi todo hecho.

-   **Decoradores y Mixins:** Para proteger las vistas, usamos herramientas como `@login_required` y `PermissionRequiredMixin`. Estos son como "guardianes" que se ejecutan antes de que se cargue la vista. Si el usuario no cumple la condición (no ha iniciado sesión o no tiene un permiso), lo redirigen a otra página (como la de login).

-   **Grupos y Permisos:** La distinción entre "Organizador" y "Administrador" se logra con el sistema de **Grupos**. Desde el panel de admin (`/admin`), creamos un grupo llamado `Organizadores` y le asignamos los permisos específicos que necesita (como `add_eventos` y `change_eventos`). Así, cualquier usuario que agreguemos a ese grupo tendrá automáticamente esos poderes.

Es un sistema súper flexible y seguro.
<br><br>
Atte.-
<br>
**Jorge Cárdenas Yañez**
