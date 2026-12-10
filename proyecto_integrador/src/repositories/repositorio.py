from sqlalchemy.orm import Session
from src.models.entidades import Usuario, Tablero, Tarea

class Repositorio:
    def __init__(self, db: Session):
        self.db = db

    # --- Usuarios ---
    def guardar_usuario(self, usuario: Usuario):
        self.db.add(usuario)
        self.db.commit()
        self.db.refresh(usuario)
        return usuario

    def buscar_usuario(self, usuario: str):
        return self.db.query(Usuario).filter(Usuario.usuario == usuario).first()

    # --- Tableros ---
    def crear_tablero(self, nombre: str, owner: str, descripcion: str = "") -> Tablero:
        t = Tablero(nombre=nombre, descripcion=descripcion, owner=owner)
        self.db.add(t)
        self.db.commit()
        self.db.refresh(t)
        return t

    def listar_tableros(self):
        return self.db.query(Tablero).all()

    def buscar_tablero(self, tablero_id: int):
        return self.db.get(Tablero, tablero_id)

    def buscar_tableros_por_texto(self, texto: str):
        # PARAMETRIZADO - nunca concatenar texto del usuario en SQL
        # Si texto es "' OR '1'='1" lo busca como texto literal y devuelve []
        return self.db.query(Tablero).filter(Tablero.nombre.like(f"%{texto}%")).all()

    # --- Tareas ---
    def crear_tarea(self, tablero_id: int, titulo: str, owner: str, prioridad: str = "media") -> Tarea:
        # TRANSACCION: crear tarea - si falla, no queda nada guardado
        try:
            tarea = Tarea(tablero_id=tablero_id, titulo=titulo, prioridad=prioridad, owner=owner)
            self.db.add(tarea)
            self.db.commit()
            self.db.refresh(tarea)
            return tarea
        except Exception:
            self.db.rollback()
            raise

    def crear_tarea_transaccional(self, tablero_id: int, titulo: str, owner: str, prioridad: str = "media"):
        # Operación compuesta para la prueba de rollback:
        # 1. Crear tarea + 2. Cambiar descripción del tablero
        # Si la segunda falla, la primera NO queda aplicada
        try:
            tarea = Tarea(tablero_id=tablero_id, titulo=titulo, prioridad=prioridad, owner=owner)
            self.db.add(tarea)
            tablero = self.db.get(Tablero, tablero_id)
            if titulo == "FALLA":
                raise ValueError("Falla simulada")
            tablero.descripcion = f"Última tarea: {titulo}"
            self.db.commit()
            self.db.refresh(tarea)
            return tarea
        except Exception:
            self.db.rollback()
            raise

    def tareas_de_tablero(self, tablero_id: int):
        return self.db.query(Tarea).filter(Tarea.tablero_id == tablero_id).all()

    def buscar_tarea(self, tarea_id: int):
        return self.db.get(Tarea, tarea_id)

    def cambiar_estado(self, tarea_id: int, nuevo_estado: str):
        tarea = self.buscar_tarea(tarea_id)
        if tarea:
            tarea.estado = nuevo_estado
            self.db.commit()
            self.db.refresh(tarea)
        return tarea

    def eliminar_tarea(self, tarea_id: int) -> bool:
        tarea = self.buscar_tarea(tarea_id)
        if tarea:
            self.db.delete(tarea)
            self.db.commit()
            return True
        return False
