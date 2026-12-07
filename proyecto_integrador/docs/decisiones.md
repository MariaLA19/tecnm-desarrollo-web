========== 1. PARA 00-propuesta.md - PEGAR ABAJO DE TODO, SIN BORRAR HITO 1 ==========

## Actualización Hito 2
### Lo que se hizo en Hito 2
- Auth real con JWT, ya no es token mock.
- Solo el dueño o admin puede modificar/eliminar.
- Código organizado por capas: routers, services, repositories, models, schemas, core.
- Validación de estado y prioridad.
- RBAC: rol user y admin.
- Inyección con Depends(get_repositorio).

### Endpoints actualizados en Hito 2
- POST /api/registro - Crea usuario real con bcrypt
- POST /api/token - Login real y entrega JWT
- GET /api/tableros - Lista solo tableros del dueño, admin ve todos
- POST /api/tableros - Crea tablero
- GET /api/tableros/{id}/tareas - Lista tareas con filtro por estado
- POST /api/tableros/{id}/tareas - Crea tarea
- DELETE /api/tareas/{id} - Elimina tarea si eres dueño o admin

### Estado actual
- Hito 1: Mock API y pruebas.
- Hito 2: Auth, capas y RBAC implementados.

========== 2. PARA docs/checkpoint-02.md - BORRAR LO VIEJO Y PEGAR ESTO ==========

# Checkpoint 02 - Hito 2 · Capas y seguridad
**Equipo:** Martha, Fernanda, Ismael
**Dominio:** Tablero -> Tarea
**Tag:** v0.2-hito2
**Fecha:** 07/12/2026

## 1. Hecho
- POST /api/registro con password_hash bcrypt, no devuelve contraseña ni hash - 201
- POST /api/token emite JWT con sub, rol y exp - 200 + access_token
- GET /api/tableros con token, user ve solo los suyos, admin ve todos - 200
- GET /api/tableros sin token - 401
- DELETE /api/tareas/{id} dueño - 204
- DELETE /api/tareas/{id} otro usuario - 403
- Capas separadas: routers/, services/, repositories/, models/, schemas/, core/
- Inyección con Depends(get_repositorio) en endpoints

## 2. Evidencia de pruebas - 10/10 en verde
1. Registro válido - 201 sin contraseña
2. Registro duplicado - 409
3. Login correcto - 200 + token
4. Login incorrecto - 401
5. Ruta protegida con token - 200
6. Ruta protegida sin token - 401
7. Token alterado - 401
8. Dueño elimina su tarea - 204
9. Otro usuario intenta eliminar - 403
10. Admin lista todos - 200
**OpenAPI:** http://127.0.0.1:8000/docs

## 3. Siguiente
- Subir decisiones.md con página del Hito 2 y checkpoint-02 a GitHub
- Verificar que todos tengan commit en Hito 2
- Preparar demo de 3 minutos

## 4. Bloqueo
Sin bloqueos por ahora.

## 5. Demo de 3 minutos
1. Registrarse
2. Login y mostrar token
3. Entrar a ruta protegida con token
4. Quitar token y mostrar 401
5. Intentar eliminar recurso ajeno y mostrar 403
6. Entrar como admin y listar todos
7. Mostrar salida de las 10 pruebas

## 6. Preguntas para el docente
- ¿El checkpoint-02 va en docs/checkpoint-02.md separado del 01?
- ¿El Hito 3 ya lo empezamos con SQLite o seguimos con memoria?

## 7. Compromiso
- [x] Todos revisaron este checkpoint.
- [x] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag es accesible.
**Firmas:** MariaLA19, Fernanda Palomo, ismaelxool23

========== 3. PARA docs/decisiones.md - BORRAR TODO Y PEGAR ESTO, YA TIENE HITO 1 + HITO 2 ==========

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
La base de datos con SQLite llega en el Hito 3. Así nos enfocamos primero en que la API funcione.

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

Qué construí: La misma API del Hito 1, ahora con capas separadas, registro/login con JWT y roles user/admin.

## 1. Cómo separé las capas
src/
├── routers/ - Solo recibe HTTP y valida el contrato
├── services/ - Reglas de negocio y permisos
├── repositories/ - Acceso a datos, todavía en memoria
├── models/ - Entidades internas Tablero y Tarea
├── schemas/ - DTOs de entrada y salida con Pydantic
└── core/ - Configuración, seguridad y dependencias
- El router no sabe cómo se guardan los datos.
- El repositorio no importa FastAPI.
- El service es el que revisa si eres dueño o admin.

## 2. Dónde vive la seguridad
- Registro POST /api/registro: guarda password_hash con bcrypt, nunca devuelve la contraseña ni el hash.
- Login POST /api/token: valida credenciales y emite JWT con sub, rol y exp.
- Rutas protegidas: exigen Authorization: Bearer <token>.
- Sin token o con token inválido / alterado: 401, no 403.
- Otro usuario intentando borrar: 403.
- user ve solo sus tableros. admin ve todos.

## 3. Qué dependencia inyecté y por qué
Inyecté get_repositorio() con Depends en los endpoints.
¿Por qué? Para poder cambiar el repositorio en pruebas sin reescribir el endpoint. Así en los tests uso un repositorio en memoria limpio y en el futuro puedo cambiar a SQLite sin tocar el router.

## 4. Roles y permisos
- user: solo ve y usa sus propios tableros.
- admin: ve todos los tableros y puede borrar tareas de otros.
- Un user no puede crear tarea en tablero de otro, regresa 403.
- El dueño puede borrar su tarea, y el admin puede borrar cualquiera. Otro user no puede, regresa 403.

## 5. Códigos de estado
- 200: Consulta correcta
- 201: Usuario, tablero o tarea creada
- 204: Tarea eliminada
- 401: Sin token o token inválido
- 403: No tienes permiso, no eres dueño ni admin
- 404: Tablero o tarea no existe
- 409: Usuario duplicado

## 6. Qué NO se construyó en este hito
- No hay base de datos real, todavía es en memoria. SQLite es del Hito 3.
- No hay frontend conectado.
- No hay OWASP completo, eso es del Hito 3.

## 7. Alternativas consideradas
Pensamos en poner toda la lógica en el router, pero la descartamos porque se mezcla todo y no se puede probar por partes. Por eso usamos services y repositories.

## 8. Compensación aceptada
Más archivos y más código, pero más ordenado y fácil de probar.

## 9. Evidencia
- pytest 10 aprobados en tests/test_hito2.py
- Tag v0.2-hito2
- Captura en docs/evidencias/hito2/pytest-hito2.png
