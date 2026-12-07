from fastapi import APIRouter, Depends, HTTPException, status
from src.core.dependencias import get_repositorio, get_usuario_actual, require_admin
from src.repositories.repositorio import Repositorio
from src.schemas.esquemas import TableroCrear, TableroRespuesta, TareaCrear, TareaRespuesta, TareaActualizarEstado

router = APIRouter(prefix="/tableros", tags=["tableros"])

@router.post("", response_model=TableroRespuesta, status_code=201)
def crear_tablero(datos: TableroCrear, usuario: dict = Depends(get_usuario_actual), repo: Repositorio = Depends(get_repositorio)):
    t = repo.crear_tablero(nombre=datos.nombre, descripcion=datos.descripcion, owner=usuario["usuario"])
    return TableroRespuesta(id=t.id, nombre=t.nombre, descripcion=t.descripcion, owner=t.owner)

@router.get("", response_model=list[TableroRespuesta])
def listar_tableros(usuario: dict = Depends(get_usuario_actual), repo: Repositorio = Depends(get_repositorio)):
    return [TableroRespuesta(id=t.id, nombre=t.nombre, descripcion=t.descripcion, owner=t.owner) for t in repo.listar_tableros()]

@router.post("/{tablero_id}/tareas", response_model=TareaRespuesta, status_code=201)
def crear_tarea(tablero_id: int, datos: TareaCrear, usuario: dict = Depends(get_usuario_actual), repo: Repositorio = Depends(get_repositorio)):
    tablero = repo.buscar_tablero(tablero_id)
    if not tablero:
        raise HTTPException(status_code=404, detail="Tablero no encontrado")
    if tablero.owner != usuario["usuario"] and usuario["rol"] != "admin":
        raise HTTPException(status_code=403, detail="No eres dueño de este tablero")
    tarea = repo.crear_tarea(tablero_id=tablero_id, titulo=datos.titulo, prioridad=datos.prioridad, owner=usuario["usuario"])
    return TareaRespuesta(id=tarea.id, tablero_id=tarea.tablero_id, titulo=tarea.titulo, estado=tarea.estado, prioridad=tarea.prioridad, owner=tarea.owner)

@router.get("/{tablero_id}/tareas", response_model=list[TareaRespuesta])
def listar_tareas(tablero_id: int, usuario: dict = Depends(get_usuario_actual), repo: Repositorio = Depends(get_repositorio)):
    if not repo.buscar_tablero(tablero_id):
        raise HTTPException(status_code=404, detail="Tablero no encontrado")
    return [TareaRespuesta(id=t.id, tablero_id=t.tablero_id, titulo=t.titulo, estado=t.estado, prioridad=t.prioridad, owner=t.owner) for t in repo.tareas_de_tablero(tablero_id)]

@router.patch("/tareas/{tarea_id}/estado", response_model=TareaRespuesta)
def cambiar_estado(tarea_id: int, datos: TareaActualizarEstado, usuario: dict = Depends(get_usuario_actual), repo: Repositorio = Depends(get_repositorio)):
    tarea = repo.buscar_tarea(tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    if tarea.owner != usuario["usuario"] and usuario["rol"] != "admin":
        raise HTTPException(status_code=403, detail="No eres dueño de esta tarea")
    tarea = repo.cambiar_estado(tarea_id, datos.estado)
    return TareaRespuesta(id=tarea.id, tablero_id=tarea.tablero_id, titulo=tarea.titulo, estado=tarea.estado, prioridad=tarea.prioridad, owner=tarea.owner)

@router.delete("/tareas/{tarea_id}", status_code=204)
def eliminar_tarea(tarea_id: int, admin: dict = Depends(require_admin), repo: Repositorio = Depends(get_repositorio)):
    if not repo.eliminar_tarea(tarea_id):
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return None