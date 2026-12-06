# Propuesta del Proyecto Integrador

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)
**Equipo:** Martha, Fernanda, Ismael
**Dominio elegido:** Mascota -> Cita
**Repositorio:** https://github.com/joseantonio1234567891011/tecnm-desarrollo-web
**Fecha:** 06/12/2026

> Entrega: **sesión 4**, antes de la clase. Extensión máxima: 2 páginas.

---

## 1. Problema y usuario

En las veterinarias pequeñas las citas se anotan en libreta o WhatsApp y se pierden o se duplican. Nuestra app "Huellitas" permite registrar mascotas y agendar sus citas desde una API. La usaría el personal de la veterinaria y los dueños para llevar control de sus mascotas. Es útil porque evita citas perdidas y deja el historial de cada mascota en un solo lugar.

## 2. Entidades

### Entidad principal: Mascota

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | sí | generado por el servidor |
| nombre | texto | sí | 1-50 caracteres |
| especie | texto | sí | perro, gato, otro |
| raza | texto | no | 1-50 caracteres |
| edad | entero | no | 0-30 años |
| dueno | texto | sí | nombre del dueño |
| usuario_id | entero | sí | dueño del registro |

### Entidad secundaria: Cita

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | sí | generado por el servidor |
| mascota_id | entero | sí | llave foránea |
| motivo | texto | sí | 1-100 caracteres |
| fecha | texto | sí | formato YYYY-MM-DD |
| estado | texto | sí | pendiente, atendida, cancelada |

### Usuario

| Campo | Tipo | Regla |
| :--- | :--- | :--- |
| id | entero | generado por el servidor |
| usuario | texto | único, 3-30 caracteres |
| password_hash | texto | nunca se devuelve |
| rol | texto | `user` o `admin` |

**Relación:** Mascota 1 -> N Cita.

## 3. Endpoints

| # | Método | Ruta | Qué hace | Auth | Hito |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | POST | `/api/registro` | Crea usuario | No | 2 |
| 2 | POST | `/api/token` | Login y JWT | No | 2 |
| 3 | GET | `/api/mascotas` | Lista mis mascotas | Sí | 1* |
| 4 | POST | `/api/mascotas` | Crea mascota | Sí | 1* |
| 5 | GET | `/api/mascotas/{id}/citas` | Lista citas de una mascota | Sí | 1* |
| 6 | POST | `/api/mascotas/{id}/citas` | Crea cita | Sí | 1* |
| 7 | GET | `/api/citas/{id}` | Consulta cita | Sí | 1* |
| 8 | DELETE | `/api/citas/{id}` | Elimina cita | Sí | 1* |
| 9 | GET | `/health` | Estado | No | 1* |
| 10 | GET | `/api/mascotas?especie=perro` | Filtra por especie | Sí | 3 |

> En el Hito 1 se usa un usuario fijo; la autenticación real llega en el Hito 2.

## 4. Reglas de negocio

1. El estado de la cita solo puede ser pendiente, atendida o cancelada.
2. No se puede crear una cita para una mascota que no existe (404).
3. La edad de la mascota debe ser entre 0 y 30.
4. Solo el dueño o un admin puede modificar/eliminar.
5. Al eliminar una cita se regresa 204, y al buscarla después 404.

## 5. Casos de prueba del Hito 1

| # | Caso | Entrada | Resultado esperado |
| :---: | :--- | :--- | :--- |
| 1 | Crear mascota válida | {"nombre":"Firulais","especie":"perro"} | 201 |
| 2 | Crear mascota inválida | {"especie":"perro"} sin nombre | 422 |
| 3 | Listar mascotas | — | 200 |
| 4 | Crear cita válida | {"motivo":"Vacuna","fecha":"2026-12-10"} | 201 |
| 5 | Cita de mascota inexistente | id 999 | 404 |
| 6 | Eliminar cita | id | 204 |
| 7 | Obtener cita eliminada | id | 404 |
| 8 | Método no permitido | PUT en /api/mascotas | 405 |

## 6. Riesgos y mitigación

| Riesgo | Probabilidad | Impacto | Mitigación |
| :--- | :---: | :---: | :--- |
| Perder datos al reiniciar (memoria) | alta | medio | En Hito 2 pasamos a SQLite |
| Confundir IDs de mascotas | media | medio | Validar que la mascota exista antes de crear cita |
| Falta de tiempo | media | alto | Repartir tareas y hacer commits pequeños |

## 7. Plan por hito

| Hito | Qué tendremos listo | Responsable principal |
| :--- | :--- | :--- |
| 1 | Mock API, OpenAPI, pruebas | Ismael|
| 2 | Capas, auth, RBAC | Fernanda |
| 3 | Persistencia, migración, OWASP | Martha |
| 4 | SPA, Dockerfile, demo | Fernanda|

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
