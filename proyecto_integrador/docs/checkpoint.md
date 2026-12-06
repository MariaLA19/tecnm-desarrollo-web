# Checkpoint del Proyecto Integrador

**Equipo:** Martha, Fernanda, Ismael
**Dominio:** Mascota -> Cita
**Checkpoint:** 01
**Hito en curso:** 1
**Fecha:** 06/12/2026
**Repositorio:** https://github.com/joseantonio1234567891011/tecnm-desarrollo-web

> Copia este archivo a `docs/checkpoint-01.md`. Extensión máxima: 1 página.
> Entrega **antes de la clase** y prepárate para una demo de 3 minutos.

---

## 1. Hecho (con evidencia)

- [x] Crear mascota (POST /api/mascotas) — evidencia: prueba 201 en pytest
- [x] Listar mascotas (GET /api/mascotas) — evidencia: prueba 200 en pytest
- [x] Crear cita de una mascota (POST /api/mascotas/{id}/citas) — evidencia: prueba 201
- [x] Consultar y eliminar cita — evidencia: pruebas 204 y 404
- [x] Validación con 422 y error 404 — evidencia: pruebas en verde

**Tag o commit actual:** `Hito 1 - Huellitas`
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
2. Mostrar GET /health
3. Crear mascota Firulais
4. Crear cita para Firulais (Vacuna)
5. Listar citas de Firulais
6. Mostrar un error controlado: crear cita con mascota 999 -> 404

## 5. Evidencia de pruebas

    8 passed - Crear mascota válida 201, inválida 422, listar 200,
    crear cita 201, cita de mascota inexistente 404,
    eliminar 204, obtener eliminada 404, método no permitido 405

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
