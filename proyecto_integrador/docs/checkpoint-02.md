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
