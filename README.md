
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

## Instalación
```bash
Creación del ambiente virtual
 py -3.12 -m venv .venv
Activación del ambiente virtual para PowerShell
.\.venv\Scripts\Activate.ps1
Instalación de dependencias de este proyecto
pip install -r requirements.txt
Generar archivos de migración
python manage.py makemigrations
python manage.py migrate
Iniciar servidor
python manage.py runserver
Una vez inicializado el servidor deberá dirigirse al siguiente enlace: http://localhost:8000
