# Checkpoint del Proyecto Integrador

**Equipo:** Martha, Fernanda, Ismael
**Dominio:** Tablero -> Tarea
**Checkpoint:** 02
**Hito en curso:** 2
**Fecha:** 07/12/2026
**Repositorio:** https://github.com/MariaLA19/tecnm-desarrollo-web

## 1. Hecho (con evidencia)

- [x] Crear usuario (POST /api/registro) — evidencia: routers/auth.py, 201
- [x] Login con JWT (POST /api/token) — evidencia: routers/auth.py, access_token
- [x] Crear tablero con token (POST /api/tableros) — evidencia: routers/tableros.py, 201
- [x] Listar tableros propios (GET /api/tableros) — evidencia: routers/tableros.py, 200
- [x] Crear tarea en mi tablero (POST /api/tableros/{id}/tareas) — evidencia: routers/tareas.py, 201
- [x] Listar tareas (GET /api/tableros/{id}/tareas) — evidencia: routers/tareas.py, 200
- [x] Cambiar estado de tarea (PATCH /api/tareas/{id}) — evidencia: routers/tareas.py, 200
- [x] Eliminar tarea solo admin (DELETE /api/tareas/{id}) — evidencia: routers/tareas.py, 204
- [x] Error 401 sin token y 403 sin permiso — evidencia: services/seguridad.py

**Tag o commit actual:** `v0.2-hito2`
**Pruebas en verde:** `10/10`
**OpenAPI:** `http://127.0.0.1:8000/docs`

## 2. Siguiente

1. [ ] Subir decisiones y checkpoint-02 ya llenos a GitHub
2. [ ] Verificar que todos los integrantes tengan commit en Hito 2
3. [ ] Preparar demo de 3 minutos para clase

**Fecha estimada de cierre:** 07/12/2026

## 3. Bloqueo

**Sin bloqueos por ahora.**

## 4. Demo de 3 minutos

1. Abrir Swagger en /docs
2. Login en /api/token y copiar access_token
3. Crear tablero "Proyecto Final"
4. Crear tarea "Hacer checkpoint-02" en ese tablero
5. Listar tareas del tablero y cambiar estado a hecha
6. Mostrar un error controlado: sin token -> 401, y user intentando borrar -> 403

## 5. Evidencia de pruebas

    10 passed - registro 201, login 200 con token, crear tablero 201 con token, sin token 401, crear tarea 201, crear tarea en tablero de otro 403, listar tareas 200, cambiar estado 200, borrar como user 403, borrar como admin 204

## 6. Preguntas para el docente

- ¿El checkpoint-02 va en docs/checkpoint-02.md separado del 01?
- ¿El Hito 3 ya lo empezamos con SQLite o seguimos con memoria?

## 7. Compromiso del equipo

- [x] Todos revisaron este checkpoint.
- [x] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag/commit es accesible.

**Firmas:** MariaLA19, Fernanda Palomo, ismaelxool23

---

### Para el docente

| Criterio | Estado |
| :--- | :--- |
| Evidencia verificable | [x] Sí [ ] No |
| Alcance respetado | [x] Sí [ ] No |
| Riesgo de cierre | [x] Bajo [ ] Medio [ ] Alto |
| Acción acordada | [ ] Revisar checkpoint en clase |
