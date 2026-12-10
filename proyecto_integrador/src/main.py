from fastapi.responses import FileResponse
from pathlib import Path
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routers import auth, tableros, libros
from src.core.database import Base, engine, get_db
from src.models import entidades
from src.core.seguridad import hash_password

load_dotenv()

app = FastAPI(title="Proyecto Integrador - Hito 4")
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "https://app.ejemplo.com").split(",")
Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in ALLOWED_ORIGINS],
    allow_credentials=False,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(auth.router, prefix="/api")
app.include_router(tableros.router, prefix="/api")
app.include_router(libros.router, prefix="/api")

@app.on_event("startup")
def crear_usuarios():
    db = next(get_db())
    try:
        if not db.query(entidades.Usuario).filter(entidades.Usuario.usuario == "ana").first():
            db.add(entidades.Usuario(usuario="ana", password_hash=hash_password("secreta"), rol="user"))
        if not db.query(entidades.Usuario).filter(entidades.Usuario.usuario == "admin").first():
            db.add(entidades.Usuario(usuario="admin", password_hash=hash_password("admin123"), rol="admin"))
        db.commit()
    finally:
        db.close()

@app.get("/")
def root():
    return FileResponse(Path(__file__).resolve().parent.parent / "frontend" / "index.html")

@app.get("/app.js")
def serve_js():
    return FileResponse(Path(__file__).resolve().parent.parent / "frontend" / "app.js")

@app.get("/health")
def health():
    return {"status": "ok", "db": "ok", "version": "1.0.0"}