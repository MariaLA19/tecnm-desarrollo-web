# Propuesta del Proyecto Integrador

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)
**Equipo:** Martha Maria Lopez Alejandro
**Dominio elegido:** Tablero → Tarea
**Repositorio:** https://github.com/MariaLA19/tecnm-desarrollo-web
**Fecha:** 09/12/2026

> Entrega: **sesión 4**, antes de la clase. Extensión máxima: 2 páginas.

---

## 1. Problema y usuario

Muchas personas pierden sus pendientes porque los anotan en papel o en notas sueltas y no saben qué ya hicieron. Nuestro proyecto es un tablero de tareas donde cada usuario crea sus tableros, por ejemplo de escuela o trabajo, y dentro de cada tablero agrega sus tareas con estado y prioridad. Lo usaría cualquier estudiante o trabajador que quiera organizar lo que tiene que hacer y ver su avance. En el Hito 3 ya no se pierde nada al reiniciar, porque todo queda guardado en base de datos.

## 2. Entidades

### Entidad principal: Tablero

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | sí | generado por el servidor |
| nombre | texto | sí | 1-100 caracteres |
| usuario_id | entero | sí | dueño del registro |
| total_tareas | entero | sí | inicia en 0, se actualiza en transacción |

### Entidad secundaria: Tarea

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | sí | generado por el servidor |
| tablero_id | entero | sí | llave foránea |
| titulo | texto | sí | 1-100 caracteres |
| estado | texto | sí | `pendiente`, `en_progreso` o `hecha` |
| prioridad | texto | sí | `baja`, `media` o `alta` |
| fecha_limite | fecha | no | formato DATE, puede ser nula |

### Usuario

| Campo | Tipo | Regla |
| :--- | :--- | :--- |
| id | entero | generado por el servidor |
| usuario | texto | único, 3–30 caracteres |
| password_hash | texto | nunca se devuelve |
| rol | texto | `user` o `admin` |

**Relación:** Tablero 1 → N Tarea.

## 3. Endpoints

Máximo 10. Marca con `*` los que existen desde el Hito 1.

| # | Método | Ruta | Qué hace | Auth | Hito |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | POST | `/api/registro` | Crea usuario | No | 2 |
| 2 | POST | `/api/token` | Login y JWT | No | 2 |
| 3 | GET | `/api/tableros` | Lista los míos | Sí | 1* |
| 4 | POST | `/api/tableros` | Crea tablero | Sí | 1* |
| 5 | GET | `/api/tableros/{id}/tareas` | Lista tareas de un tablero | Sí | 1* |
| 6 | POST | `/api/tableros/{id}/tareas` | Crea tarea en un tablero | Sí | 1* |
| 7 | GET | `/api/tareas/{id}` | Consulta una tarea | Sí | 1* |
| 8 | DELETE | `/api/tareas/{id}` | Elimina una tarea | Sí | 1* |
| 9 | GET | `/health` | Estado | No | 1* |
| 10 | GET | `/api/tableros/buscar?texto=` | Busca tableros por nombre, protegida contra SQLi | Sí | 3 |

> En el Hito 1 se usa un usuario fijo; la autenticación real llega en el Hito 2.

## 4. Reglas de negocio

1. El estado solo puede ser `pendiente`, `en_progreso` o `hecha`.
2. La prioridad solo puede ser `baja`, `media` o `alta`.
3. El nombre del tablero y el título de la tarea deben tener de 1 a 100 caracteres.
4. Solo el dueño o un admin puede modificar/eliminar sus tableros y tareas.
5. Al crear una tarea, `total_tareas` del tablero aumenta en 1 en la misma transacción. Si falla, hace rollback y no queda nada a medias.

## 5. Casos de prueba del Hito 1

| # | Caso | Entrada | Resultado esperado |
| :---: | :--- | :--- | :--- |
| 1 | Crear tablero válido | `{"nombre": "Proyecto"}` | 201 |
| 2 | Crear tablero inválido | `{"nombre": ""}` | 422 |
| 3 | Listar tableros | — | 200 |
| 4 | Crear tarea válida | `{"titulo": "Hacer reporte", "estado": "pendiente", "prioridad": "alta"}` | 201 |
| 5 | Tarea de un tablero inexistente | `id = 999` | 404 |
| 6 | Eliminar tarea | `id = 1` | 204 |
| 7 | Obtener tarea eliminada | `id = 1` | 404 |
| 8 | Método no permitido | `DELETE /api/tableros` | 405 |

## 6. Riesgos y mitigación

| Riesgo | Probabilidad | Impacto | Mitigación |
| :--- | :---: | :---: | :--- |
| Migración de Alembic falla en SQLite | media | alto | Usar `batch_alter_table` y probar `upgrade head` y `downgrade base` desde base vacía |
| SQL Injection en la búsqueda | media | alto | Usar consultas parametrizadas de SQLAlchemy con `ilike`, nunca concatenar texto. Payload `' OR '1'='1` regresa `[]` |
| Perder datos al reiniciar | baja | alto | Usar persistencia real en SQLite con SQLAlchemy, no listas en memoria |

## 7. Plan por hito

| Hito | Qué tendremos listo | Responsable principal |
| :--- | :--- | :--- |
| 1 | Mock API, OpenAPI, pruebas | Martha |
| 2 | Capas, auth, RBAC | Fernanda |
| 3 | Persistencia, migración, OWASP | Ismael |
| 4 | SPA, Dockerfile, demo | Martha, Fernanda, Ismael |

## 8. Roles y compromiso

| Integrante | Rol principal | Horas estimadas por semana | Commits por hito |
| :--- | :--- | :---: | :---: |
| Martha | Backend / datos | 6 | 1+ |
| Fernanda | Frontend / calidad | 6 | 1+ |
| Ismael | Backend / seguridad | 6 | 1+ |

- [x] Todos leyeron la guía oficial.
- [x] Todos aceptan el alcance y las reglas.
- [x] Todos se comprometen a tener al menos un commit por hito.

## 9. Declaración de alcance

Confirmamos que el proyecto:

- [x] Usa **2 entidades de negocio + usuario**.
- [x] Tiene **8–10 endpoints**.
- [x] No incluye pagos, chat, tiempo real, IA, apps móviles ni APIs externas.
- [x] Usa el stack permitido.
- [x] No copia el dominio ni el código de los laboratorios.

**Firmas:** MarthaLA19
