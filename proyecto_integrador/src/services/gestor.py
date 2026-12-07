from src.models.entidades import Tablero, Tarea

class Gestor:
    def __init__(self):
        self.tableros: list[Tablero] = []
        self.tareas: list[Tarea] = []
        self._next_tablero = 1
        self._next_tarea = 1

    def crear_tablero(self, nombre: str, owner: str, descripcion: str = "") -> Tablero:
        t = Tablero(id=self._next_tablero, nombre=nombre, descripcion=descripcion, owner=owner)
        self._next_tablero += 1
        self.tableros.append(t)
        return t

    def crear_tarea(self, tablero_id: int, titulo: str, owner: str, prioridad: str = "media") -> Tarea:
        tarea = Tarea(id=self._next_tarea, tablero_id=tablero_id, titulo=titulo, prioridad=prioridad, owner=owner)
        self._next_tarea += 1
        self.tareas.append(tarea)
        return tarea

    def tareas_de_tablero(self, tablero_id: int) -> list[Tarea]:
        return [t for t in self.tareas if t.tablero_id == tablero_id]

    def cambiar_estado(self, tarea_id: int, nuevo_estado: str):
        for t in self.tareas:
            if t.id == tarea_id:
                t.estado = nuevo_estado
                return t
        return None