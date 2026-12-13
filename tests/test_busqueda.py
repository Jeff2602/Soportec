def test_buscar_con_apostrofe(client):
    r = client.get("/", query_string={"q": "O'Neil"})
    assert r.status_code == 200
