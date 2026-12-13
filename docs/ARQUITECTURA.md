# Arquitectura de SoporTec
Sistema de tickets de soporte y mantenimiento de PC.
Tecnología: Python, Flask, SQLite (SQL a mano) y pytest.

## Organización
- soportec/__init__.py: crea y configura la app
- soportec/db.py: tablas y datos de ejemplo
- soportec/rutas.py: páginas web
- soportec/servicios.py: lógica de tickets
- soportec/templates/: pantallas
- tests/: pruebas

## Base de datos
- tecnicos: id, nombre
- tickets: id, cliente, equipo, falla, estado, tecnico_id

## Flujos
Listar y buscar (/), crear (/tickets), ver (/tickets/id)
y cambiar estado (/tickets/id/estado).

## Cómo correr y probar
python run.py
python -m pytest -q  (línea base: 3 pruebas)

## Riesgos observados
- El buscador pega el texto dentro del SQL (inyección SQL).
- Un ticket sin técnico hace caer la página de detalle.
- Se puede cambiar a cualquier estado.
- No hay historial ni inicio de sesión.
