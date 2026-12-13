from datetime import datetime
from flask import current_app
from .db import get_db

ESTADOS = ["RECIBIDO", "REVISION", "MANTENIMIENTO", "PRUEBAS", "ENTREGADO", "CANCELADO"]


def listar(texto=""):
    sql = "SELECT * FROM tickets"
    if texto:
        sql += " WHERE cliente LIKE ?"
    return get_db().execute(sql + " ORDER BY id", [f"%{texto}%"] if texto else []).fetchall()


def obtener(tid):
    return get_db().execute(
        "SELECT t.*, x.nombre AS tecnico FROM tickets t "
        "LEFT JOIN tecnicos x ON x.id = t.tecnico_id WHERE t.id = ?", (tid,)).fetchone()


def crear(cliente, equipo, falla):
    c = get_db()
    cur = c.execute("INSERT INTO tickets (cliente, equipo, falla) VALUES (?, ?, ?)",
                    (cliente, equipo, falla))
    c.commit()
    return cur.lastrowid


PERMITIDOS = {
    "RECIBIDO": ["REVISION", "CANCELADO"],
    "REVISION": ["MANTENIMIENTO", "CANCELADO"],
    "MANTENIMIENTO": ["PRUEBAS", "CANCELADO"],
    "PRUEBAS": ["ENTREGADO", "MANTENIMIENTO", "CANCELADO"]}

def cambiar_estado(tid, nuevo, motivo=""):
    de = obtener(tid)["estado"]
    if nuevo not in PERMITIDOS.get(de, []):
        raise ValueError(f"No se puede pasar de {de} a {nuevo}")
    if (de, nuevo) == ("PRUEBAS", "MANTENIMIENTO") and not motivo.strip():
        raise ValueError("Escribe el motivo para volver a mantenimiento")
    c = get_db()
    c.execute("UPDATE tickets SET estado = ? WHERE id = ?", (nuevo, tid))
    c.execute("INSERT INTO historial (ticket_id, de, a, usuario, fecha, motivo) VALUES (?,?,?,?,?,?)",
              (tid, de, nuevo, current_app.config["USUARIO_ACTUAL"],
               datetime.now().strftime("%d/%m/%Y %H:%M"), motivo))
    c.commit()

def historial_de(tid):
    return get_db().execute("SELECT * FROM historial WHERE ticket_id = ? ORDER BY id", (tid,)).fetchall()
