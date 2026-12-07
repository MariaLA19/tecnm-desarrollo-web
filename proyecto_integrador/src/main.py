from fastapi import FastAPI
from src.routers import auth, tableros

app = FastAPI(title="Proyecto Integrador - Hito 2")

app.include_router(auth.router, prefix="/api")
app.include_router(tableros.router, prefix="/api")

@app.get("/")
def root():
    return {"mensaje": "API Hito 2 funcionando"}