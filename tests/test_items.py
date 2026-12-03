NEW_ITEM = {
    "title": "Garrafa azul",
    "description": "Garrafa térmica com adesivo",
    "kind": "lost",
    "location": "Bloco B",
    "contact": "aluno@exemplo.com",
}


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_crud_flow(client):
    created = client.post("/items", json=NEW_ITEM)
    assert created.status_code == 201
    item = created.json()
    assert item["status"] == "open"

    assert client.get(f"/items/{item['id']}").json()["title"] == NEW_ITEM["title"]

    patched = client.patch(f"/items/{item['id']}", json={"status": "resolved"})
    assert patched.json()["status"] == "resolved"

    assert client.delete(f"/items/{item['id']}").status_code == 204
    assert client.get(f"/items/{item['id']}").status_code == 404


def test_list_filters(client):
    client.post("/items", json=NEW_ITEM)
    client.post("/items", json={**NEW_ITEM, "kind": "found"})

    assert len(client.get("/items").json()) == 2
    assert len(client.get("/items", params={"kind": "found"}).json()) == 1


def test_invalid_kind_is_rejected(client):
    assert client.post("/items", json={**NEW_ITEM, "kind": "x"}).status_code == 422
