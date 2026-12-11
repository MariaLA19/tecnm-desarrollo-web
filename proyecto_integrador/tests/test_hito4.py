import pathlib
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)
ROOT = pathlib.Path(__file__).resolve().parents[1]

def test_hito4_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert r.json()["db"] == "ok"

def test_hito4_docs():
    r = client.get("/docs")
    assert r.status_code == 200

def test_hito4_dockerfile_no_root():
    text = (ROOT / "Dockerfile").read_text(encoding="utf-8", errors="ignore")
    assert "appuser" in text
    assert "USER appuser" in text

def test_hito4_env_example():
    text = (ROOT / ".env.example").read_text(encoding="utf-8", errors="ignore")
    assert "ENTORNO" in text
