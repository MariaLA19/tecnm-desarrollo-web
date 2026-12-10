from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.core.seguridad import get_current_user
from src.models.entidades import Tablero, Tarea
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

@router.get("/tableros")
def listar_tableros(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Tablero).filter(Tablero.owner == user["usuario"]).all()

@router.post("/tableros")
def crear_tablero(datos: TableroIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    t = Tablero(nombre=datos.nombre, descripcion=datos.descripcion, owner=user["usuario"])
    db.add(t); db.commit(); db.refresh(t)
    return t

@router.get("/tableros/buscar")
def buscar_tableros(
    q: str = "",
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    query = db.query(Tablero).filter(Tablero.owner == user["usuario"])
    if q:
        query = query.filter(Tablero.nombre.ilike(f"%{q}%"))
    return query.all()

@router.post("/tableros/transaccional")
def crear_transaccional(datos: TableroIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        t = Tablero(nombre=datos.nombre, descripcion=datos.descripcion, owner=user["usuario"])
        db.add(t); db.flush()
        tarea = Tarea(tablero_id=t.id, titulo="Tarea inicial", owner=user["usuario"])
        db.add(tarea)
        db.commit(); db.refresh(t)
        return {"tablero": t, "tarea_creada": True}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Transaccion revertida: {e}")

@router.post("/tableros/{tablero_id}/tareas")
def crear_tarea(tablero_id: int, datos: TareaIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    tab = db.query(Tablero).filter(Tablero.id == tablero_id, Tablero.owner == user["usuario"]).first()
    if not tab:
        raise HTTPException(status_code=404, detail="Tablero no encontrado")
    tarea = Tarea(tablero_id=tablero_id, titulo=datos.titulo, estado=datos.estado, prioridad=datos.prioridad, fecha_limite=datos.fecha_limite, owner=user["usuario"])
    db.add(tarea); db.commit(); db.refresh(tarea)
    return tarea

@router.get("/tableros/{tablero_id}/tareas")
def listar_tareas(tablero_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Tarea).filter(Tarea.tablero_id == tablero_id, Tarea.owner == user["usuario"]).all()

@router.delete("/tableros/{tablero_id}/tareas/{tarea_id}", status_code=204)
def eliminar_tarea(tablero_id: int, tarea_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    tarea = db.query(Tarea).filter(Tarea.id == tarea_id, Tarea.tablero_id == tablero_id).first()
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    if tarea.owner != user["usuario"]:
        raise HTTPException(status_code=403, detail="No puedes eliminar tareas de otro usuario")
    db.delete(tarea)
    db.commit()
    return None