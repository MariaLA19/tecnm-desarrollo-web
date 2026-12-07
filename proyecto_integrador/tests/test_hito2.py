from fastapi.testclient import TestClient
from src.main import app
import uuid

client = TestClient(app)

def _uniq():
    return uuid.uuid4().hex[:6]

def _registro(usuario, password="123456", rol="usuario"):
    r = client.post("/api/auth/registro", json={"usuario": usuario, "password": password, "rol": rol})
    return r

def _token(usuario, password="123456"):
    r = client.post("/api/auth/token", data={"username": usuario, "password": password})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}

def _crear_tablero_con_tarea(headers):
    t = client.post("/api/tableros", json={"nombre": "Tab", "descripcion": "d"}, headers=headers)
    assert t.status_code == 201, t.text
    tid = t.json()["id"]
    tarea = client.post(f"/api/tableros/{tid}/tareas", json={"titulo": "Tarea 1", "prioridad": "alta"}, headers=headers)
    assert tarea.status_code == 201, tarea.text
    return tid, tarea.json()["id"]

# 1. Registro OK 201
def test_1_registro_ok():
    u = f"user_{_uniq()}"
    assert _registro(u).status_code == 201

# 2. Registro duplicado -> 400
def test_2_registro_duplicado():
    u = f"dup_{_uniq()}"
    assert _registro(u).status_code == 201
    assert _registro(u).status_code == 400

# 3. Login OK -> 200 y tiene token
def test_3_login_ok():
    u = f"log_{_uniq()}"
    _registro(u)
    r = client.post("/api/auth/token", data={"username": u, "password": "123456"})
    assert r.status_code == 200
    assert "access_token" in r.json()

# 4. Login con password mal -> 401
def test_4_login_incorrecto():
    u = f"bad_{_uniq()}"
    _registro(u)
    r = client.post("/api/auth/token", data={"username": u, "password": "mal"})
    assert r.status_code == 401

# 5. Crear tablero sin token -> 401
def test_5_tablero_sin_token():
    r = client.post("/api/tableros", json={"nombre": "Sin auth", "descripcion": "x"})
    assert r.status_code == 401

# 6. Crear tablero con token -> 201
def test_6_crear_tablero_con_token():
    u = f"tab_{_uniq()}"
    _registro(u)
    h = _token(u)
    r = client.post("/api/tableros", json={"nombre": "Mi tab", "descripcion": "d"}, headers=h)
    assert r.status_code == 201
    assert r.json()["owner"] == u

# 7. Crear tarea en tablero que no existe -> 404
def test_7_tarea_tablero_no_existe():
    u = f"nf_{_uniq()}"
    _registro(u)
    h = _token(u)
    r = client.post("/api/tableros/99999/tareas", json={"titulo": "x", "prioridad": "baja"}, headers=h)
    assert r.status_code == 404

# 8. Cambiar estado OK (dueño)
def test_8_cambiar_estado_ok():
    u = f"est_{_uniq()}"
    _registro(u)
    h = _token(u)
    _, tarea_id = _crear_tablero_con_tarea(h)
    r = client.patch(f"/api/tableros/tareas/{tarea_id}/estado", json={"estado": "en_progreso"}, headers=h)
    assert r.status_code == 200
    assert r.json()["estado"] == "en_progreso"

# 9. Cambiar estado de otro usuario -> 403
def test_9_cambiar_estado_otro_403():
    u1 = f"a_{_uniq()}"
    u2 = f"b_{_uniq()}"
    _registro(u1); _registro(u2)
    h1 = _token(u1); h2 = _token(u2)
    _, tarea_id = _crear_tablero_con_tarea(h1)
    r = client.patch(f"/api/tableros/tareas/{tarea_id}/estado", json={"estado": "hecho"}, headers=h2)
    assert r.status_code == 403

# 10. Borrar tarea: no-admin -> 403, admin -> 204
def test_10_borrar_tarea_admin():
    u = f"u_{_uniq()}"
    adm = f"admin_{_uniq()}"
    _registro(u); _registro(adm, rol="admin")
    h_u = _token(u); h_adm = _token(adm)
    _, tarea_id = _crear_tablero_con_tarea(h_u)
    # usuario normal no puede borrar
    assert client.delete(f"/api/tableros/tareas/{tarea_id}", headers=h_u).status_code == 403
    # admin sí puede
    assert client.delete(f"/api/tableros/tareas/{tarea_id}", headers=h_adm).status_code == 204