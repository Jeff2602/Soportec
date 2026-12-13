from flask import Blueprint, abort, redirect, render_template, request, url_for

from . import servicios

bp = Blueprint("web", __name__)


@bp.get("/")
def inicio():
    q = request.args.get("q", "")
    return render_template("lista.html", tickets=servicios.listar(q), q=q)


@bp.post("/tickets")
def nuevo():
    f = request.form
    servicios.crear(f["cliente"], f["equipo"], f["falla"])
    return redirect(url_for("web.inicio"))


@bp.get("/tickets/<int:tid>")
def detalle(tid):
    t = servicios.obtener(tid) or abort(404)
    return render_template("detalle.html", t=t, estados=servicios.ESTADOS,
                           tecnico=t["tecnico"].upper() if t["tecnico"] else "Sin asignar")


@bp.post("/tickets/<int:tid>/estado")
def estado(tid):
    servicios.cambiar_estado(tid, request.form["estado"])
    return redirect(url_for("web.detalle", tid=tid))
