# Checkpoint 03 · Persistencia y OWASP

**Equipo:** Martha Maria Lopez Alejandro
**Dominio:** Tablero → Tarea
**Tag:** `v0.3-hito3`
**Fecha:** 09/12/2026

## 1. Qué se entregó

- API en FastAPI con persistencia real en SQLite con SQLAlchemy.
- Esquema usuarios -> tableros -> tareas.
- Migración Alembic `ac8c173e2588` que crea el esquema.
- `alembic upgrade head` crea las tablas desde una base vacía.
- `alembic downgrade base` deja la base limpia.
- Seed con usuario admin y 5 registros de ejemplo.
- Los datos ya sobreviven al reinicio del servidor.

## 2. Esquema

- `usuarios`: id, usuario, password_hash, rol
- `tableros`: id, nombre, usuario_id (FK a usuarios.id), total_tareas
- `tareas`: id, tablero_id (FK a tableros.id), titulo, estado, prioridad, fecha_limite
- Relación: Un usuario tiene muchos tableros. Un tablero tiene muchas tareas. Una tarea pertenece a un solo tablero.

## 3. Operación transaccional

Crear una tarea y actualizar el contador del tablero.

- Se inserta en `tareas` y se aumenta `tableros.total_tareas` en 1, en la misma transacción.
- Si la segunda parte falla, la primera hace rollback y no queda nada guardado a medias.
- Es todo o nada.

## 4. Migración

- Se usó `batch_alter_table` porque SQLite no permite borrar columnas ni agregar llaves foráneas con un ALTER normal.
- Primero se agregan `usuario_id` y `total_tareas` con `op.add_column`, fuera del batch.
- Después en un segundo batch se crea la FK `fk_tableros_usuario_id` y se borran `owner` y `descripcion`.
- Se le tuvo que poner nombre a la llave foránea porque SQLite lo exige en modo batch.
- No se usó `create_all()` porque no es versionado y no se puede revertir.

## 5. Seguridad OWASP

### SQL Injection
- Búsqueda: `GET /api/tableros/buscar?texto=` y `GET /api/tableros/{id}/tareas`
- Nunca se concatena el texto del usuario en SQL.
- Se usan consultas parametrizadas de SQLAlchemy con `ilike`.
- Payload `' OR '1'='1` regresa `{"tableros": []}`, no toda la tabla.
- Búsqueda normal `?texto=proyecto` sí regresa resultados.

### CORS
- No se usa `*`.
- Solo se permite el origen de la SPA `https://app.ejemplo.com`.
- `OPTIONS` con ese origen regresa 200 con cabecera CORS.
- Otro origen no recibe cabecera y el navegador lo bloquea.

### Secretos
- Variables en `.env`, que no se sube al repo.
- Existe `.env.example` que documenta qué variables se necesitan.
- Contraseñas con hash, nunca en texto plano.

## 6. Códigos de estado

- 200: Consulta correcta, búsqueda correcta, incluso con payload de SQLi
- 201: Tablero o tarea creada
- 204: Tarea eliminada
- 404: Tablero o tarea no existe, padre inexistente
- 422: Datos inválidos, hijo inválido

## 7. Evidencia

- `GET /health` -> 200
- `GET /api/tableros/buscar?texto=' OR '1'='1` -> 200 con `[]`
- `POST /api/tableros/{id}/tareas` -> 201 y `total_tareas` aumenta en 1
- `alembic upgrade head` desde base vacía -> crea tablas
- `alembic downgrade base` -> deja base limpia

## 8. Qué falta para el Hito 4

- SPA
- Dockerfile
- Demo final
