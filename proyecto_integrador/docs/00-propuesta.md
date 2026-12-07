# Propuesta del Proyecto Integrador

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)
**Equipo:** Martha, Fernanda, Ismael
**Dominio elegido:** Tablero -> Tarea
**Repositorio:** https://github.com/MariaLA19/tecnm-desarrollo-web/blob/main/proyecto_integrador/docs/00-propuesta.md
**Fecha:** 06/12/2026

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

| # | Método | Ruta | Qué hace | Auth | Hito |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | POST | `/api/registro` | Crea usuario mock | No | 1* |
| 2 | POST | `/api/token` | Login mock y token | No | 1* |
| 3 | GET | `/api/tableros` | Lista tableros | Sí | 1* |
| 4 | POST | `/api/tableros` | Crea tablero | Sí | 1* |
| 5 | GET | `/api/tableros/{id}/tareas` | Lista tareas de un tablero | Sí | 1* |
| 6 | POST | `/api/tableros/{id}/tareas` | Crea tarea | Sí | 1* |
| 7 | DELETE | `/api/tareas/{id}` | Elimina tarea | Sí | 1* |
| 8 | GET | `/health` | Estado | No | 1* |
| 9 | GET | `/api/tableros/{id}/tareas?estado=pendiente` | Filtra tareas por estado | Sí | 1* |

> En el Hito 1 se usa un usuario fijo y token mock; la autenticación real llega en el Hito 2.

## 4. Reglas de negocio

1. El estado de la tarea solo puede ser pendiente, en_progreso o hecha.
2. La prioridad solo puede ser baja, media o alta.
3. No se puede crear una tarea para un tablero que no existe (404).
4. No se puede listar tareas de un tablero que no existe (404).
5. Solo el dueño o un admin puede modificar/eliminar.
6. Al eliminar una tarea se regresa 204, y al buscarla después 404.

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
| 8 | Eliminar tarea inexistente | id 999 | 404 |

## 6. Riesgos y mitigación

| Riesgo | Probabilidad | Impacto | Mitigación |
| :--- | :---: | :---: | :--- |
| Perder datos al reiniciar (memoria) | alta | medio | En Hito 2 pasamos a SQLite |
| Confundir IDs de tableros | media | medio | Validar que el tablero exista antes de crear tarea |
| Falta de tiempo | media | alto | Repartir tareas y hacer commits pequeños |

## 7. Plan por hito

| Hito | Qué tendremos listo | Responsable principal |
| :--- | :--- | :--- |
| 1 | Mock API, OpenAPI, pruebas | Ismael |
| 2 | Capas, auth, RBAC | Fernanda |
| 3 | Persistencia, migración, OWASP | Martha |
| 4 | SPA, Dockerfile, demo | Fernanda |

## 8. Roles y compromiso

| Integrante | Rol principal | Horas estimadas por semana | Commits por hito |
| :--- | :--- | :---: | :---: |
| Martha | Backend/datos | 5 | 2 |
| Fernanda | Frontend/calidad | 5 | 2 |
| Ismael | Backend / pruebas | 5 | 2 |

- [x] Todos leyeron la guía oficial.
- [x] Todos aceptan el alcance y las reglas.
- [x] Todos se comprometen a tener al menos un commit por hito.

## 9. Declaración de alcance

Confirmamos que el proyecto:

- [x] Usa **2 entidades de negocio + usuario**.
- [x] Tiene **8-10 endpoints**.
- [x] No incluye pagos, chat, tiempo real, IA, apps móviles ni APIs externas.
- [x] Usa el stack permitido.
- [x] No copia el dominio ni el código de los laboratorios.

**Firmas:** MariaLA19, FernandaPalomo, ismaelxool23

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
