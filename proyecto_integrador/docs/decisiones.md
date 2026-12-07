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


---

# Decisiones de Diseño - Hito 2 - Capas y seguridad

Equipo: Martha, Fernanda, Ismael
Dominio: Tablero (1) -> Tarea (N)
Fecha: 07/12/2026
Tag: v0.2-hito2

Qué construí: API con registro, login con JWT, crear tableros, crear tareas, cambiar estado y borrar con rol admin.

## 1. Decisiones de diseño

### 1.1 Capas
Separamos en routers, services, repositories, schemas, models.
- **Router:** solo recibe la petición.
- **Service:** tiene la lógica, revisa permisos.
- **Repository:** guarda los datos.
- **Schema:** valida con Pydantic.
- **Model:** es la forma de la tarea y el tablero.

### 1.2 Seguridad con JWT
- Registro en `/api/registro` guarda usuario con contraseña hasheada.
- Login en `/api/token` regresa un `access_token`.
- Sin token, las rutas de tableros y tareas regresan 401.
- Usamos `Depends` para validar el token en cada ruta protegida.

### 1.3 Roles y permisos
- **user:** solo ve y usa sus propios tableros.
- **admin:** ve todos los tableros y puede borrar tareas de otros.
- Un `user` no puede crear tarea en tablero de otro, regresa 403.
- Un `user` no puede borrar tarea, solo `admin` puede, si no regresa 403.

### 1.4 Códigos de estado
- 201: Usuario, tablero o tarea creada
- 401: Sin token o token inválido
- 403: No tienes permiso
- 404: Tablero o tarea no existe

## 2. Qué NO se construyó en este hito
- No hay base de datos real, todavía es en memoria
- No hay frontend conectado
- No hay OWASP completo, eso es del Hito 3

## 3. Alternativas consideradas
Pensamos en poner toda la lógica en el router, pero la descartamos porque se mezcla todo y no se puede probar por partes. Por eso usamos services y repositories.

## 4. Trade-off aceptado
Más archivos y más código, pero más ordenado y fácil de probar.

## 5. Evidencia
- `pytest` 10 passed en `tests/test_hito2.py`
- Tag `v0.2-hito2`
- Captura en `docs/evidencias/hito2/pytest-hito2.png`
