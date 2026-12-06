# Decisiones de Diseño - Hito 1 - Tablero -> Tarea

Equipo: Martha, Fernanda, Ismael
Dominio: Tablero (1) -> Tarea (N)
Qué construí: API en FastAPI para crear tableros y sus tareas. Un tablero puede tener muchas tareas, una tarea pertenece a un solo tablero.

## 1. Decisiones de diseño

### 1.1 Dominio elegido
Elegimos Tablero -> Tarea porque es un caso real y fácil de entender.
- **Tablero:** id, nombre, descripcion, usuario_id
- **Tarea:** id, tablero_id, titulo, estado, prioridad, fecha_limite
- Relación: Un tablero puede tener muchas tareas.

### 1.2 Stack
- **Lenguaje:** Python
- **Framework:** FastAPI
- **Servidor:** Uvicorn
- **Pruebas:** pytest + TestClient
- Elegimos FastAPI porque genera la documentación sola y valida los datos con Pydantic.

### 1.3 Persistencia
En este hito usamos almacenamiento en memoria (diccionarios de Python).
La base de datos con SQLite llega en el Hito 2. Así nos enfocamos primero en que la API funcione.

### 1.4 Usuario fijo
Usamos un usuario fijo con `usuario_id = 1`.
La autenticación con JWT llega en el Hito 2. En este hito `/api/registro` y `/api/token` son mock y regresan un token falso `token-mock-hito1`.

### 1.5 Códigos de estado
- 200: Consulta correcta
- 201: Tablero o tarea creada
- 204: Tarea eliminada
- 404: Tablero o tarea no existe
- 405: Método no permitido
- 422: Datos inválidos

### 1.6 Validación
Validamos con Pydantic y Enum que el tablero tenga nombre de 1-100 caracteres, y que la tarea tenga titulo de 1-100 caracteres. El estado solo puede ser pendiente, en_progreso o hecha. La prioridad solo puede ser baja, media o alta. Si falta algo o es inválido, FastAPI regresa 422.

### 1.7 Filtro
En `GET /api/tableros/{id}/tareas` se puede filtrar por estado con `?estado=pendiente`, `?estado=en_progreso` o `?estado=hecha`.

## 2. Qué NO se construyó en este hito
- No hay base de datos (se usa memoria)
- No hay login / JWT real
- No hay frontend conectado
- No se puede crear una tarea sin un tablero que exista

## 3. Alternativas consideradas
Pensamos en usar Flask, pero elegimos FastAPI porque es más rápido para validar y documentar. Pensamos en guardar en archivos JSON, pero mejor usamos diccionarios en memoria para el Hito 1.
