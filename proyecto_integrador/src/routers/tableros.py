from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.core.seguridad import get_current_user
from src.models.entidades import Tablero, Tarea, Usuario
from pydantic import BaseModel

router = APIRouter(tags=["tableros"])

class TableroIn(BaseModel):
    nombre: str
    descripcion: str = ""

class TareaIn(BaseModel):
    titulo: str
    estado: str = "pendiente"
    prioridad: str = "media"
    fecha_limite: str | None = None

def get_usuario_id(db, user):
    u = db.query(Usuario).filter(Usuario.usuario == user["usuario"]).first()
    if not u:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")
    return u.id

def tablero_de_usuario(db, tablero_id, uid):
    return db.query(Tablero).filter(Tablero.id == tablero_id, Tablero.usuario_id == uid).first()

def tarea_to_dict(t):
    return {"id": t.id, "tablero_id": t.tablero_id, "titulo": t.titulo, "estado": t.estado, "prioridad": t.prioridad, "fecha_limite": str(t.fecha_limite) if t.fecha_limite else None}

def tablero_to_dict(t):
    return {"id": t.id, "nombre": t.nombre, "descripcion": "", "usuario_id": t.usuario_id}

@router.get("/tableros")
def listar_tableros(db: Session = Depends(get_db), user=Depends(get_current_user)):
    uid = get_usuario_id(db, user)
    return [tablero_to_dict(t) for t in db.query(Tablero).filter(Tablero.usuario_id == uid).all()]

@router.post("/tableros", status_code=201)
def crear_tablero(datos: TableroIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    uid = get_usuario_id(db, user)
    t = Tablero(nombre=datos.nombre, usuario_id=uid)
    db.add(t); db.commit(); db.refresh(t)
    return tablero_to_dict(t)

@router.get("/tableros/buscar")
def buscar_tableros(q: str = "", db: Session = Depends(get_db), user=Depends(get_current_user)):
    uid = get_usuario_id(db, user)
    query = db.query(Tablero).filter(Tablero.usuario_id == uid)
    if q:
        query = query.filter(Tablero.nombre.ilike(f"%{q}%"))
    return [tablero_to_dict(t) for t in query.all()]

@router.post("/tableros/transaccional")
def crear_transaccional(datos: TableroIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        uid = get_usuario_id(db, user)
        t = Tablero(nombre=datos.nombre, usuario_id=uid)
        db.add(t); db.flush()
        tarea = Tarea(tablero_id=t.id, titulo="Tarea inicial")
        db.add(tarea)
        db.commit(); db.refresh(t)
        return {"tablero": tablero_to_dict(t), "tarea_creada": True}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Transaccion revertida: {e}")

@router.post("/tableros/{tablero_id}/tareas", status_code=201)
def crear_tarea(tablero_id: int, datos: TareaIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    uid = get_usuario_id(db, user)
    tab = tablero_de_usuario(db, tablero_id, uid)
    if not tab:
        raise HTTPException(status_code=404, detail="Tablero no encontrado")
    tarea = Tarea(tablero_id=tablero_id, titulo=datos.titulo, estado=datos.estado, prioridad=datos.prioridad)
    db.add(tarea); db.commit(); db.refresh(tarea)
    return tarea_to_dict(tarea)

@router.get("/tableros/{tablero_id}/tareas")
def listar_tareas(tablero_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    uid = get_usuario_id(db, user)
    tab = tablero_de_usuario(db, tablero_id, uid)
    if not tab:
        raise HTTPException(status_code=404, detail="Tablero no encontrado")
    return [tarea_to_dict(t) for t in db.query(Tarea).filter(Tarea.tablero_id == tablero_id).all()]

@router.delete("/tableros/{tablero_id}/tareas/{tarea_id}", status_code=204)
def eliminar_tarea(tablero_id: int, tarea_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    uid = get_usuario_id(db, user)
    tab = tablero_de_usuario(db, tablero_id, uid)
    if not tab:
        raise HTTPException(status_code=403, detail="No puedes eliminar tareas de otro usuario")
    tarea = db.query(Tarea).filter(Tarea.id == tarea_id, Tarea.tablero_id == tablero_id).first()
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    db.delete(tarea); db.commit()
    return None