from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum

app = FastAPI(title="Tablero - Tarea API - Hito 1")

tableros = {}
tareas = {}
next_tablero_id = 1
next_tarea_id = 1

class Estado(str, Enum):
    pendiente = "pendiente"
    en_progreso = "en_progreso"
    hecha = "hecha"

class Prioridad(str, Enum):
    baja = "baja"
    media = "media"
    alta = "alta"

class TableroCreate(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    descripcion: Optional[str] = ""

class TableroOut(TableroCreate):
    id: int
    usuario_id: int = 1

class TareaCreate(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=100)
    estado: Estado = Estado.pendiente
    prioridad: Prioridad = Prioridad.media
    fecha_limite: Optional[str] = None

class TareaOut(TareaCreate):
    id: int
    tablero_id: int

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/registro", status_code=201)
def registro():
    return {"id": 1, "usuario": "demo", "rol": "user"}

@app.post("/api/token")
def token():
    return {"access_token": "token-mock-hito1", "token_type": "bearer"}

@app.post("/api/tableros", response_model=TableroOut, status_code=201)
def crear_tablero(data: TableroCreate):
    global next_tablero_id
    t = {"id": next_tablero_id, **data.model_dump(), "usuario_id": 1}
    tableros[next_tablero_id] = t
    next_tablero_id += 1
    return t

@app.get("/api/tableros", response_model=list[TableroOut])
def listar_tableros():
    return list(tableros.values())

@app.get("/api/tableros/{tablero_id}/tareas", response_model=list[TareaOut])
def listar_tareas(tablero_id: int, estado: Optional[Estado] = Query(None)):
    if tablero_id not in tableros:
        raise HTTPException(404, "Tablero no encontrado")
    res = [t for t in tareas.values() if t["tablero_id"] == tablero_id]
    if estado:
        res = [t for t in res if t["estado"] == estado]
    return res

@app.post("/api/tableros/{tablero_id}/tareas", response_model=TareaOut, status_code=201)
def crear_tarea(tablero_id: int, data: TareaCreate):
    global next_tarea_id
    if tablero_id not in tableros:
        raise HTTPException(404, "Tablero no encontrado")
    t = {"id": next_tarea_id, "tablero_id": tablero_id, **data.model_dump()}
    tareas[next_tarea_id] = t
    next_tarea_id += 1
    return t

@app.delete("/api/tareas/{tarea_id}", status_code=204)
def eliminar_tarea(tarea_id: int):
    if tarea_id not in tareas:
        raise HTTPException(404, "Tarea no encontrada")
    del tareas[tarea_id]
    return None