from fastapi.testclient import TestClient
from src.main import app
import uuid

client = TestClient(app)

def _uniq():
    return uuid.uuid4().hex[:6]

def _token(usuario):
    r_reg = client.post("/api/registro", json={"usuario": usuario, "password": "123456", "rol": "usuario"})
    assert r_reg.status_code == 201, r_reg.text
    r = client.post("/api/token", json={"usuario": usuario, "password": "123456"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}

def test_hito3_crear_tablero_y_tarea():
    u = f"h3_{_uniq()}"
    h = _token(u)
    t = client.post("/api/tableros", json={"nombre": "Tab H3", "descripcion": "d"}, headers=h)
    assert t.status_code == 201, t.text
    tid = t.json()["id"]
    tarea = client.post(f"/api/tableros/{tid}/tareas", json={"titulo": "Tarea H3", "prioridad": "alta"}, headers=h)
    assert tarea.status_code == 201, tarea.text
    assert tarea.json()["titulo"] == "Tarea H3"

def test_hito3_listar_tableros():
    u = f"h3list_{_uniq()}"
    h = _token(u)
    client.post("/api/tableros", json={"nombre": "Tab List", "descripcion": "d"}, headers=h)
    r = client.get("/api/tableros", headers=h)
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_hito3_listar_tareas_y_eliminar():
    u = f"h3del_{_uniq()}"
    h = _token(u)
    t = client.post("/api/tableros", json={"nombre": "Tab Del", "descripcion": "d"}, headers=h)
    tid = t.json()["id"]
    tarea = client.post(f"/api/tableros/{tid}/tareas", json={"titulo": "T1", "prioridad": "baja"}, headers=h)
    tarea_id = tarea.json()["id"]
    r = client.get(f"/api/tableros/{tid}/tareas", headers=h)
    assert r.status_code == 200
    assert len(r.json()) == 1
    r2 = client.delete(f"/api/tableros/{tid}/tareas/{tarea_id}", headers=h)
    assert r2.status_code == 204
    r3 = client.get(f"/api/tableros/{tid}/tareas", headers=h)
    assert r3.json() == []

def test_hito3_sin_token_401():
    r = client.post("/api/tableros", json={"nombre": "Sin auth", "descripcion": "x"})
    assert r.status_code == 401
