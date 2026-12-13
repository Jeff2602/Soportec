def test_ticket_sin_tecnico(client):
    r = client.get("/tickets/2")
    assert r.status_code == 200
    assert "Sin asignar" in r.get_data(as_text=True)
