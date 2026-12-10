import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routers import auth, tableros

load_dotenv()

app = FastAPI(title="Proyecto Integrador - Hito 3")

ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "https://app.ejemplo.com").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in ALLOWED_ORIGINS],
    allow_credentials=False,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(auth.router, prefix="/api")
app.include_router(tableros.router, prefix="/api")

@app.get("/")
def root():
    return {"mensaje": "API Hito 3 funcionando"}