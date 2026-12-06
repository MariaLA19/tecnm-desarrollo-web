# Checkpoint del Proyecto Integrador

**Equipo:** Martha, Fernanda, Ismael
**Dominio:** Tablero -> Tarea
**Checkpoint:** 01
**Hito en curso:** 1
**Fecha:** 06/12/2026
**Repositorio:** https://github.com/MariaLA19/tecnm-desarrollo-web/blob/main/proyecto_integrador/docs/00-propuesta.md

> Copia este archivo a `docs/checkpoint-01.md`. Extensión máxima: 1 página.
> Entrega **antes de la clase** y prepárate para una demo de 3 minutos.

---

## 1. Hecho (con evidencia)

- [x] Crear tablero (POST /api/tableros) — evidencia: main.py en src/main.py, 201
- [x] Listar tableros (GET /api/tableros) — evidencia: main.py, 200
- [x] Crear tarea de un tablero (POST /api/tableros/{id}/tareas) — evidencia: main.py, 201
- [x] Listar tareas con filtro por estado (GET /api/tableros/{id}/tareas?estado=pendiente) — evidencia: main.py
- [x] Eliminar tarea (DELETE /api/tareas/{id}) — evidencia: main.py, 204
- [x] Validación 422 y error 404 Tablero/Tarea no encontrada — evidencia: main.py
- [x] Auth mock (POST /api/registro y POST /api/token) — evidencia: main.py, token-mock-hito1

**Tag o commit actual:** `Hito 1 - Tablero-Tarea`
**Pruebas en verde:** `8/8`
**OpenAPI:** `http://127.0.0.1:8000/docs`

## 2. Siguiente

1. [ ] Subir propuesta y decisiones ya llenas a GitHub
2. [ ] Verificar que todos los integrantes tengan al menos 1 commit
3. [ ] Preparar demo de 3 minutos para clase

**Fecha estimada de cierre:** 07/12/2026

## 3. Bloqueo

**Sin bloqueos por ahora.**

## 4. Demo de 3 minutos

1. Abrir Swagger en /docs
2. Mostrar GET /health -> status ok
3. Crear tablero "Proyecto Final"
4. Crear tarea "Hacer checkpoint" en ese tablero
5. Listar tareas del tablero con filtro estado=pendiente
6. Mostrar un error controlado: crear tarea con tablero 999 -> 404 Tablero no encontrado

## 5. Evidencia de pruebas

    8 passed - Crear tablero 201, listar tableros 200, crear tarea 201,
    listar tareas 200, tarea de tablero inexistente 404,
    eliminar tarea 204, eliminar inexistente 404, validar titulo vacio 422

## 6. Preguntas para el docente

- ¿La propuesta con 3 integrantes está bien aunque la plantilla diga 2?
- ¿El Hito 2 ya lo empezamos con SQLite o seguimos con memoria?

## 7. Compromiso del equipo

- [x] Todos revisaron este checkpoint.
- [x] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag/commit es accesible.

**Firmas:** MariaLA19, FernandaPalomo, ismaelxool23

---

### Para el docente

| Criterio | Estado |
| :--- | :--- |
| Evidencia verificable | [x] Sí [ ] No |
| Alcance respetado | [x] Sí [ ] No |
| Riesgo de cierre | [x] Bajo [ ] Medio [ ] Alto |
| Acción acordada | [ ] Revisar propuesta en clase |
