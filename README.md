# Verdulería Yanelli

CRUD de Productos, Proveedores y Clientes (Django 4.2, MySQL/MariaDB XAMPP).

## Requisitos
- Python 3.11
- MariaDB/XAMPP (BD: veryanelli)
- Django 4.2.x, PyMySQL

## Setup
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt

# Configuración BD en yane/settings.py:
# ENGINE: mysql, NAME: veryanelli, USER: root (o el tuyo), HOST: 127.0.0.1, PORT: 3306.

python manage.py migrate
python manage.py createsuperuser  # admin / 123456
python manage.py runserver

## Rutas
/               -> Home
/productos/     -> Lista, crear/editar/borrar
/proveedores/   -> Lista, crear/editar/borrar
/clientes/      -> Lista, crear/editar/borrar
/admin/         -> Administración

## Evidencias
- Capturas de listas, formularios, edición y eliminación.
- Export SQL de la BD: phpMyAdmin -> Exportar -> Rápido (veryanelli).
