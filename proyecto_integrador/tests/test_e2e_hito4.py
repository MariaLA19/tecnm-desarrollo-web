from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_hito4_flujo_completo():
    # 1. Salud
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

    # 2. Crear libro
    r = client.post("/api/libros", json={"titulo": "Rayuela", "anio": 1963})
    assert r.status_code in [200, 201]

    # 3. Listar libros
    r = client.get("/api/libros")
    assert r.status_code == 200

    # 4. Login ana
    r = client.post("/api/token", json={"usuario": "ana", "password": "secreta"})
    assert r.status_code == 200
    token_ana = r.json()["access_token"]

    # 5. Perfil ana
    r = client.get("/api/perfil", headers={"Authorization": f"Bearer {token_ana}"})
    assert r.status_code == 200

    # 6. Ana no entra a admin
    r = client.get("/api/admin/panel", headers={"Authorization": f"Bearer {token_ana}"})
    assert r.status_code == 403

    # 7. Login admin
    r = client.post("/api/token", json={"usuario": "admin", "password": "admin123"})
    assert r.status_code == 200
    token_admin = r.json()["access_token"]

    # 8. Admin sí entra
    r = client.get("/api/admin/panel", headers={"Authorization": f"Bearer {token_admin}"})
    assert r.status_code == 200