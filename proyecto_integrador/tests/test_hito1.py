from fastapi.testclient import TestClient
from src.main import app
client = TestClient(app)

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_registro():
    assert client.post("/api/registro").status_code == 201

def test_token():
    assert client.post("/api/token").status_code == 200

def test_crear_tablero():
    r = client.post("/api/tableros", json={"nombre": "Mi tablero"})
    assert r.status_code == 201
    assert r.json()["id"] == 1

def test_listar_tableros():
    assert client.get("/api/tableros").status_code == 200

def test_crear_tarea():
    r = client.post("/api/tableros/1/tareas", json={"titulo": "Hacer tarea", "estado": "pendiente"})
    assert r.status_code == 201

def test_filtrar_tareas_por_estado():
    r = client.get("/api/tableros/1/tareas?estado=pendiente")
    assert r.status_code == 200
    assert all(t["estado"] == "pendiente" for t in r.json())

def test_error_tablero_no_existe():
    assert client.post("/api/tableros/999/tareas", json={"titulo": "x"}).status_code == 404