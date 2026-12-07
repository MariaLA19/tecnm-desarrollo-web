from src.models.entidades import Usuario, Tablero, Tarea

class Repositorio:
    def __init__(self):
        self.usuarios: dict[str, Usuario] = {}
        self.tableros: list[Tablero] = []
        self.tareas: list[Tarea] = []
        self._next_tablero = 1
        self._next_tarea = 1

    # --- Usuarios ---
    def guardar_usuario(self, usuario: Usuario):
        self.usuarios[usuario.usuario] = usuario
        return usuario

    def buscar_usuario(self, usuario: str):
        return self.usuarios.get(usuario)

    # --- Tableros ---
    def crear_tablero(self, nombre: str, owner: str, descripcion: str = "") -> Tablero:
        t = Tablero(id=self._next_tablero, nombre=nombre, descripcion=descripcion, owner=owner)
        self._next_tablero += 1
        self.tableros.append(t)
        return t

    def listar_tableros(self):
        return self.tableros

    def buscar_tablero(self, tablero_id: int):
        for t in self.tableros:
            if t.id == tablero_id:
                return t
        return None

    # --- Tareas ---
    def crear_tarea(self, tablero_id: int, titulo: str, owner: str, prioridad: str = "media") -> Tarea:
        tarea = Tarea(id=self._next_tarea, tablero_id=tablero_id, titulo=titulo, prioridad=prioridad, owner=owner)
        self._next_tarea += 1
        self.tareas.append(tarea)
        return tarea

    def tareas_de_tablero(self, tablero_id: int):
        return [t for t in self.tareas if t.tablero_id == tablero_id]

    def buscar_tarea(self, tarea_id: int):
        for t in self.tareas:
            if t.id == tarea_id:
                return t
        return None

    def cambiar_estado(self, tarea_id: int, nuevo_estado: str):
        tarea = self.buscar_tarea(tarea_id)
        if tarea:
            tarea.estado = nuevo_estado
        return tarea

    def eliminar_tarea(self, tarea_id: int) -> bool:
        tarea = self.buscar_tarea(tarea_id)
        if tarea:
            self.tareas.remove(tarea)
            return True
        return False