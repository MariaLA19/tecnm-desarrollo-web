from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["libros"])
libros_db = []

class Libro(BaseModel):
    titulo: str
    anio: int

@router.post("/libros", status_code=201)
def crear_libro(libro: Libro):
    nuevo = {"id": len(libros_db) + 1, "titulo": libro.titulo, "anio": libro.anio}
    libros_db.append(nuevo)
    return nuevo

@router.get("/libros")
def listar_libros():
    return libros_db