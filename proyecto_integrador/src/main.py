import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routers import auth, tableros
from src.core.database import Base, engine
from src.models import entidades

app = FastAPI(title="Proyecto Integrador - Hito 3")

# Crear las tablas si no existen
Base.metadata.create_all(bind=engine)

# CORS con lista blanca, NUNCA con *
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("CORS_ORIGIN", "https://app.ejemplo.com")],
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api")
app.include_router(tableros.router, prefix="/api")

@app.get("/")
def root():
    return {"mensaje": "API Hito 3 funcionando"}
