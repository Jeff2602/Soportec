import pytest
from soportec import servicios as s

def mover(*estados):
    for e in estados:
        s.cambiar_estado(1, e)

def falla(estado):
    with pytest.raises(ValueError):
        mover(estado)

def test_no_salta_pasos(app):
    with app.app_context():
        falla("ENTREGADO")

def test_historial(app):
    with app.app_context():
        mover("REVISION")
        h = s.historial_de(1)[-1]
        assert (h["de"], h["a"], h["usuario"]) == ("RECIBIDO", "REVISION", "recepcion")
        assert h["fecha"]

def test_volver_exige_motivo(app):
    with app.app_context():
        mover("REVISION", "MANTENIMIENTO", "PRUEBAS")
        falla("MANTENIMIENTO")
        s.cambiar_estado(1, "MANTENIMIENTO", "sigue fallando")
        assert s.historial_de(1)[-1]["motivo"] == "sigue fallando"

def test_entregado_es_final(app):
    with app.app_context():
        mover("REVISION", "MANTENIMIENTO", "PRUEBAS", "ENTREGADO")
        falla("CANCELADO")

def test_cancelar(app):
    with app.app_context():
        mover("CANCELADO")

def test_pantalla_avisa(client):
    r = client.post("/tickets/1/estado", data={"estado": "ENTREGADO"}, follow_redirects=True)
    assert "No se puede pasar" in r.get_data(as_text=True)
