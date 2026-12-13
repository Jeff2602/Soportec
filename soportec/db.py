import sqlite3

from flask import current_app, g

ESQUEMA = """
CREATE TABLE IF NOT EXISTS tecnicos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS tickets (
  id INTEGER PRIMARY KEY, cliente TEXT NOT NULL, equipo TEXT NOT NULL,
  falla TEXT NOT NULL, estado TEXT NOT NULL DEFAULT 'RECIBIDO',
  tecnico_id INTEGER REFERENCES tecnicos(id));
CREATE TABLE IF NOT EXISTS historial (id INTEGER PRIMARY KEY,
  ticket_id INTEGER, de TEXT, a TEXT, usuario TEXT, fecha TEXT, motivo TEXT);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def cerrar(_=None):
    c = g.pop("db", None)
    if c:
        c.close()


def iniciar():
    c = get_db()
    c.executescript(ESQUEMA)
    if not c.execute("SELECT 1 FROM tecnicos").fetchone():
        c.execute("INSERT INTO tecnicos VALUES (1, 'Ana Ruiz')")
        c.executemany(
            "INSERT INTO tickets (cliente, equipo, falla, tecnico_id) VALUES (?, ?, ?, ?)",
            [("Carlos Gómez", "PC de escritorio", "Se apaga solo", 1),
             ("Marta Díaz", "Portátil Lenovo", "Muy lento", None)])
    c.commit()
