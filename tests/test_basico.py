from soportec import servicios


def test_inicio(client):
    assert client.get("/").status_code == 200


def test_detalle_con_tecnico(client):
    assert client.get("/tickets/1").status_code == 200


def test_crear_ticket(app):
    with app.app_context():
        tid = servicios.crear("Luis", "PC", "No prende")
        assert servicios.obtener(tid)["estado"] == "RECIBIDO"
