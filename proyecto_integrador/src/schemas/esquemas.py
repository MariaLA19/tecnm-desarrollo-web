from pydantic import BaseModel

# --- Auth ---
class UsuarioCrear(BaseModel):
    usuario: str
    password: str
    rol: str = "user"

class UsuarioRespuesta(BaseModel):
    usuario: str
    rol: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

# --- Tableros ---
class TableroCrear(BaseModel):
    nombre: str
    descripcion: str = ""

class TableroRespuesta(BaseModel):
    id: int
    nombre: str
    descripcion: str = ""
    owner: str

# --- Tareas ---
class TareaCrear(BaseModel):
    titulo: str
    prioridad: str = "media"

class TareaRespuesta(BaseModel):
    id: int
    tablero_id: int
    titulo: str
    estado: str
    prioridad: str
    owner: str

class TareaActualizarEstado(BaseModel):
    estado: str