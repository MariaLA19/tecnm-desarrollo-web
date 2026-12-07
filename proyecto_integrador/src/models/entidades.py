from dataclasses import dataclass

@dataclass
class Usuario:
    usuario: str
    password_hash: str
    rol: str = "user"

@dataclass
class Tablero:
    id: int
    nombre: str
    descripcion: str = ""
    owner: str = ""

@dataclass
class Tarea:
    id: int
    tablero_id: int
    titulo: str
    estado: str = "pendiente"
    prioridad: str = "media"
    fecha_limite: str | None = None
    owner: str = ""