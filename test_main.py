def test_listar_produtos(client):

    response = client.get("/api/produtos")

    assert response.status_code == 200

    produtos = response.json()

    assert len(produtos) >= 2


def test_compra_sucesso(client):

    payload = {
        "produto": "teclado",
        "cartao": "123456",
        "cupom": "GEEK20"
    }

    response = client.post("/api/comprar", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "sucesso"

    assert data["valor_pago"] == 160.0