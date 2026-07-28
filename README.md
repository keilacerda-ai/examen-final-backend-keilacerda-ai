
---

## README Backend

# Examen Final - Backend

API REST desarrollada con Django REST Framework para la gestión de artistas y álbumes musicales.

## Tecnologías

- Django
- Django REST Framework
- OAuth2 Provider
- SQLite
- Python

## Funcionalidades

- API REST.
- CRUD de artistas.
- CRUD de álbumes.
- Autenticación OAuth 2.0.
- Protección de endpoints.
- Respuestas JSON.

# Instalación del proyecto Backend

## 1. Creación del ambiente virtual

Crear un ambiente virtual utilizando Python 3.12:

```bash
py -3.12 -m venv .venv
```

## 2. Activación del ambiente virtual

Para PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

## 3. Instalación de dependencias

Instalar todas las dependencias requeridas por el proyecto:

```bash
pip install -r requirements.txt
```

---

# Migraciones de la base de datos

Generar los archivos de migración:

```bash
python manage.py makemigrations
```

Aplicar las migraciones a la base de datos:

```bash
python manage.py migrate
```

---

# Ejecución del servidor

Iniciar el servidor de desarrollo de Django:

```bash
python manage.py runserver
```

Una vez iniciado el servidor, acceder a la aplicación mediante el siguiente enlace:

```
http://localhost:8000
```
