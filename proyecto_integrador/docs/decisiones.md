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

- ## Hito 3 · Persistencia y OWASP

**Fecha:** 09/12/2026
**Tag:** `v0.3-hito3`

- **Qué construí:** API en FastAPI con persistencia real en SQLite con SQLAlchemy. Esquema usuarios -> tableros -> tareas. Migración Alembic `ac8c173e2588` que crea el esquema y se puede revertir con `downgrade base`. Los datos ya sobreviven al reinicio del servidor.
- **Decisión de diseño:** Esquema Tablero -> Tarea. `tableros.usuario_id` es FK a `usuarios.id`. `tareas.tablero_id` es FK a `tableros.id`. Operación transaccional: crear una tarea y actualizar `tableros.total_tareas` en la misma transacción, si falla una parte hace rollback y no queda nada a medias. Migración con `batch_alter_table` porque SQLite no permite borrar columnas ni agregar llaves foráneas con ALTER normal. La búsqueda usa consultas parametrizadas de SQLAlchemy con `ilike`, por eso `' OR '1'='1` se trata como texto y regresa `[]`. CORS con lista blanca, solo `https://app.ejemplo.com`, no se usa `*`.
- **Alternativa descartada:** Usar `create_all()` en el arranque y listas en memoria. Se descartó porque no es versionado y no se puede revertir.
- **Trade-off aceptado:** Usar SQLite en lugar de PostgreSQL, más simple para desarrollo, pero menos apto para producción.
- **Qué falta para el Hito 4:** SPA, Dockerfile y demo final.

