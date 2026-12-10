# Propuesta del Proyecto Integrador

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)
**Equipo:** Martha Maria Lopez Alejandro
**Dominio elegido:** Tablero → Tarea
**Repositorio:** https://github.com/MariaLA19/tecnm-desarrollo-web/blob/main/proyecto_integrador/docs/00-propuesta.md
**Fecha:** 09/12/2026

> Entrega: **sesión 4**, antes de la clase. Extensión máxima: 2 páginas.

---

## 1. Problema y usuario

En equipos pequeños las tareas se anotan en libreta o WhatsApp y se pierden o se duplican. Nuestra app permite crear tableros y organizar sus tareas por estado y prioridad desde una API. La usaría cualquier equipo o estudiante para llevar control de sus pendientes. Es útil porque evita tareas perdidas y deja el avance de cada tablero en un solo lugar.

## 2. Entidades

### Entidad principal: Tablero

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | sí | generado por el servidor |
| nombre | texto | sí | 1-100 caracteres |
| descripcion | texto | no | puede ir vacío |
| usuario_id | entero | sí | dueño del registro, fijo 1 en Hito 1 |
| total_tareas | entero | sí | inicia en 0, se actualiza en transacción en Hito 3 |

### Entidad secundaria: Tarea

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | sí | generado por el servidor |
| tablero_id | entero | sí | llave foránea |
| titulo | texto | sí | 1-100 caracteres |
| estado | texto | sí | pendiente, en_progreso, hecha |
| prioridad | texto | sí | baja, media, alta |
| fecha_limite | texto | no | puede ir vacío |

### Usuario

| Campo | Tipo | Regla |
| :--- | :--- | :--- |
| id | entero | generado por el servidor |
| usuario | texto | único, en Hito 1 es demo |
| password_hash | texto | nunca se devuelve |
| rol | texto | `user` o `admin` |

**Relación:** Tablero 1 -> N Tarea.

## 3. Endpoints

Máximo 10. Marca con `*` los que existen desde el Hito 1.

| # | Método | Ruta | Qué hace | Auth | Hito |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | POST | `/api/registro` | Crea usuario | No | 2 |
| 2 | POST | `/api/token` | Login y JWT | No | 2 |
| 3 | GET | `/api/tableros` | Lista los míos | Sí | 1* |
| 4 | POST | `/api/tableros` | Crea tablero | Sí | 1* |
| 5 | GET | `/api/tableros/{id}/tareas` | Lista tareas de un tablero | Sí | 1* |
| 6 | POST | `/api/tableros/{id}/tareas` | Crea tarea | Sí | 1* |
| 7 | GET | `/api/tareas/{id}` | Consulta una tarea | Sí | 1* |
| 8 | DELETE | `/api/tareas/{id}` | Elimina tarea | Sí | 1* |
| 9 | GET | `/health` | Estado | No | 1* |
| 10 | GET | `/api/tableros/buscar?texto=` | Busca tableros por nombre, protegida contra SQLi | Sí | 3 |

> En el Hito 1 se usa un usuario fijo; la autenticación real llega en el Hito 2.

## 4. Reglas de negocio

1. El estado de la tarea solo puede ser pendiente, en_progreso o hecha.
2. La prioridad solo puede ser baja, media o alta.
3. No se puede crear una tarea para un tablero que no existe (404).
4. No se puede listar tareas de un tablero que no existe (404).
5. Solo el dueño o un admin puede modificar/eliminar.
6. Al eliminar una tarea se regresa 204, y al buscarla después 404.
7. Al crear una tarea, total_tareas del tablero aumenta en 1 en la misma transacción. Si falla, hace rollback y no queda nada a medias.

## 5. Casos de prueba del Hito 1

| # | Caso | Entrada | Resultado esperado |
| :---: | :--- | :--- | :--- |
| 1 | Crear tablero válido | {"nombre":"Proyecto Final"} | 201 |
| 2 | Crear tablero inválido | {"nombre":""} vacío | 422 |
| 3 | Listar tableros | — | 200 |
| 4 | Crear tarea válida | {"titulo":"Hacer checkpoint"} | 201 |
| 5 | Tarea de tablero inexistente | id 999 | 404 |
| 6 | Listar tareas con filtro | ?estado=pendiente | 200 |
| 7 | Eliminar tarea | id | 204 |
| 8 | Obtener tarea eliminada | id | 404 |

## 6. Riesgos y mitigación

| Riesgo | Probabilidad | Impacto | Mitigación |
| :--- | :---: | :---: | :--- |
| Perder datos al reiniciar (memoria) | alta | medio | En Hito 3 pasamos a SQLite con persistencia real |
| Confundir IDs de tableros | media | medio | Validar que el tablero exista antes de crear tarea |
| Falta de tiempo | media | alto | Hacer commits pequeños y probar cada cambio |
| SQL Injection en la búsqueda | media | alto | Usar consultas parametrizadas de SQLAlchemy con ilike, nunca concatenar texto. Payload ' OR '1'='1 regresa [] |
| Migración de Alembic falla en SQLite | media | alto | Usar batch_alter_table y probar upgrade head y downgrade base desde base vacía |

## 7. Plan por hito

| Hito | Qué tendremos listo | Responsable principal |
| :--- | :--- | :--- |
| 1 | Mock API, OpenAPI, pruebas | Martha |
| 2 | Capas, auth, RBAC | Martha |
| 3 | Persistencia, migración, OWASP | Martha |
| 4 | SPA, Dockerfile, demo | Martha |

## 8. Roles y compromiso

| Integrante | Rol principal | Horas estimadas por semana | Commits por hito |
| :--- | :--- | :---: | :---: |
| Martha Maria Lopez Alejandro | Backend / datos / frontend / calidad | 6 | 2 |

- [x] Leí la guía oficial.
- [x] Acepto el alcance y las reglas.
- [x] Me comprometo a tener al menos un commit por hito.

## 9. Declaración de alcance

Confirmo que el proyecto:

- [x] Usa **2 entidades de negocio + usuario**.
- [x] Tiene **8-10 endpoints**.
- [x] No incluye pagos, chat, tiempo real, IA, apps móviles ni APIs externas.
- [x] Usa el stack permitido.
- [x] No copia el dominio ni el código de los laboratorios.

**Firmas:** MariaLA19

Actualización Hito 1
### Lo que se hizo en Hito 1
- Mock API en FastAPI para tableros y tareas.
- Usuario fijo con usuario_id = 1 y token mock.
- Documentación automática en /docs.
- Validación con Pydantic para nombre y titulo de 1-100 caracteres.
- Datos en memoria con diccionarios, se pierden al reiniciar.

### Endpoints del Hito 1

| Método | Ruta | Qué hace |
| :--- | :--- | :--- |
| POST | /api/registro | Crea usuario mock |
| POST | /api/token | Login mock y token |
| GET | /api/tableros | Lista tableros |
| POST | /api/tableros | Crea tablero |
| GET | /api/tableros/{id}/tareas | Lista tareas de un tablero |
| POST | /api/tableros/{id}/tareas | Crea tarea |
| DELETE | /api/tareas/{id} | Elimina tarea |
| GET | /health | Estado |

### Estado actual
- Hito 1: Mock API y pruebas listas.

Actualización Hito 2
### Lo que se hizo en Hito 2
- Auth real con JWT, ya no es token mock.
- Solo el dueño o admin puede modificar/eliminar.
- Código organizado por capas: rutas, servicios, repositorio.
- Validación de estado y prioridad.
- RBAC: rol `user` y `admin`.

### Endpoints actualizados en Hito 2

| Método | Ruta | Qué hace |
| :--- | :--- | :--- |
| POST | /api/registro | Crea usuario real |
| POST | /api/token | Login real y entrega JWT |
| GET | /api/tableros | Lista solo tableros del dueño |
| POST | /api/tableros | Crea tablero |
| GET | /api/tableros/{id}/tareas | Lista tareas con filtro por estado |
| POST | /api/tableros/{id}/tareas | Crea tarea |
| DELETE | /api/tareas/{id} | Elimina tarea si eres dueño o admin |

### Estado actual
- Hito 1: Mock API y pruebas.
- Hito 2: Auth, capas y RBAC implementados.

Actualización Hito 3
### Lo que se hizo en Hito 3
- Persistencia real en SQLite con SQLAlchemy, ya no hay listas en memoria.
- Esquema usuarios -> tableros -> tareas, con FK tableros.usuario_id y tareas.tablero_id.
- Migración Alembic ac8c173e2588 que crea el esquema. upgrade head crea tablas desde base vacía, downgrade base deja base limpia.
- Operación transaccional: crear tarea + actualizar tableros.total_tareas en la misma transacción, si falla hace rollback.
- Búsqueda protegida contra SQL Injection con consultas parametrizadas e ilike.
- CORS con lista blanca, solo https://app.ejemplo.com, no se usa *.
- Seed con usuario admin y 5 registros de ejemplo.
- Secretos en .env, existe .env.example, contraseñas con hash.

### Endpoints actualizados en Hito 3

| Método | Ruta | Qué hace |
| :--- | :--- | :--- |
| GET | /api/tableros/buscar?texto= | Busca tableros por nombre, protegida contra SQLi |
| POST | /api/tableros/{id}/tareas | Crea tarea y actualiza total_tareas en transacción |
| GET | /api/tableros/{id}/tareas | Lista tareas de un tablero |
| GET | /health | Estado |

### Estado actual
- Hito 1: Mock API y pruebas.
- Hito 2: Auth, capas y RBAC implementados.
- Hito 3: Persistencia, migración y OWASP implementados.
