from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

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
    return render_template("detalle.html", t=t, estados=servicios.PERMITIDOS.get(t["estado"], []), historial=servicios.historial_de(tid),
                           tecnico=t["tecnico"].upper() if t["tecnico"] else "Sin asignar")


@bp.post("/tickets/<int:tid>/estado")
def estado(tid):
    try:
        servicios.cambiar_estado(tid, request.form["estado"], request.form.get("motivo", ""))
    except ValueError as e:
        flash(str(e))
    return redirect(url_for("web.detalle", tid=tid))
