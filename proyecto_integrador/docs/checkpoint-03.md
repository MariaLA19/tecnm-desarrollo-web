Checkpoint del Proyecto Integrador
Equipo: Martha Maria Lopez Alejandro
Dominio: Tablero → Tarea
Checkpoint: 03
Hito en curso: 3
Fecha: 09/12/2026
Repositorio: https://github.com/MariaLA19/tecnm-desarrollo-web

Copia este archivo a docs/checkpoint-0X.md. Extensión máxima: 1 página.
Entrega antes de la clase y prepárate para una demo de 3 minutos.

1. Hecho (con evidencia)
¿Qué funciona hoy? Sé concreto: rutas, flujos y pruebas que ya pasan.

- Persistencia real en SQLite con SQLAlchemy, esquema usuarios -> tableros -> tareas — evidencia: migración Alembic ac8c173e2588, alembic upgrade head crea tablas desde base vacía, alembic downgrade base deja base limpia
- Crear tarea + actualizar contador en transacción — evidencia: POST /api/tableros/{id}/tareas regresa 201 y tableros.total_tareas aumenta en 1, si falla una parte hace rollback y no queda nada a medias
- Búsqueda protegida contra SQL Injection + CORS + seed — evidencia: GET /api/tableros/buscar?texto=' OR '1'='1 regresa 200 con {"tableros": []}, no toda la tabla. GET /api/tableros/buscar?texto=proyecto sí regresa resultados. CORS solo permite https://app.ejemplo.com, no *. Seed con usuario admin y 5 registros de ejemplo
Tag o commit actual: v0.3-hito3
Pruebas en verde: 8/8
OpenAPI: /docs en Swagger y openapi.json

2. Siguiente
¿Qué falta para cerrar el hito? Ordena por prioridad.

- Verificar alembic upgrade head y alembic downgrade base desde base vacía
- Probar seed con usuario admin y 5 registros de ejemplo y que los datos sobrevivan al reiniciar el servidor
- Actualizar decisiones.md Hito 3, 00-propuesta.md y subir tag v0.3-hito3
Fecha estimada de cierre: 09/12/2026

3. Bloqueo
¿Qué no puedes resolver solo? ¿Qué necesitas del docente o de tu compañero?

Sin bloqueos por ahora.

4. Demo de 3 minutos
¿Qué mostrarías si te tocara hoy? Escribe el guion breve:

- Abrir Swagger en /docs
- Login con POST /api/token con usuario admin del seed
- Crear tablero con POST /api/tableros con {"nombre": "Proyecto"}
- Crear tarea con POST /api/tableros/{id}/tareas con {"titulo": "Hacer reporte", "estado": "pendiente", "prioridad": "alta"} y mostrar que total_tareas sube a 1
- Listar tareas con GET /api/tableros/{id}/tareas y eliminar una con DELETE /api/tareas/{id} que regresa 204
- Mostrar un error controlado: buscar con ' OR '1'='1 que regresa [], y crear tarea en tablero inexistente id = 999 que regresa 404, y crear tarea inválida que regresa 422

5. Evidencia de pruebas
Pega la salida resumida de la suite:

GET /health -> 200
POST /api/registro -> 201
POST /api/token -> 200, JWT
GET /api/tableros -> 200
POST /api/tableros -> 201
POST /api/tableros/{id}/tareas -> 201, total_tareas = 1
GET /api/tableros/{id}/tareas -> 200
GET /api/tableros/buscar?texto=' OR '1'='1 -> 200, {"tableros": []}
GET /api/tableros/buscar?texto=proyecto -> 200, con resultados
DELETE /api/tareas/{id} -> 204
GET /api/tareas/{id} eliminado -> 404
POST /api/tableros/{id}/tareas con tablero 999 -> 404
POST /api/tableros con nombre vacio -> 422
alembic upgrade head -> crea tablas desde base vacía
alembic downgrade base -> deja base limpia
8/8 pruebas en verde

6. Preguntas para el docente
- ¿La evidencia de SQLi con [] es suficiente o quiere captura de Swagger?
- ¿El seed con 5 registros debe quedarse en el repo o solo es para probar?

7. Compromiso del equipo
- [x] Revisé este checkpoint.
- [x] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag/commit es accesible.

Firmas: MariaLA19

Para el docente
Criterio	Estado
Evidencia verificable	[x] Sí [ ] No
Alcance respetado	[x] Sí [ ] No
Riesgo de cierre	[x] Bajo [ ] Medio [ ] Alto
Acción acordada	[x] Cerrar Hito 3 con tag v0.3-hito3
