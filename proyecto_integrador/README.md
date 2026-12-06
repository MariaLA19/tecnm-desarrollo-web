# Proyecto Integrador · Tablero - Tarea API

Curso: Desarrollo de Aplicaciones Web (DAB-2201)
Equipo: Martha, Fernanda, Ismael
Dominio elegido: Tablero -> Tarea
Repositorio: https://github.com/MariaLA19/tecnm-desarrollo-web
Docente: MCC. Iván Márquez Larios (ijmarquez1)

Guía oficial del proyecto: GUIA.md

## 1. ¿Qué resuelve?
Tablero - Tarea ayuda a organizar tareas por tableros.
Antes todo se anotaba en papel y se perdían las tareas. Ahora se crea un tablero y se le agregan sus tareas desde la API.

## 2. Alcance
- Entidad principal: Tablero
- Entidad hija: Tarea
- Relación 1:N: Un Tablero puede tener muchas Tareas

## 3. Cómo arrancar
cd proyecto_integrador
pip install -r requirements.txt
uvicorn src.main:app --reload
La API queda en: http://127.0.0.1:8000

## 4. Rutas principales
GET /health -> {"status":"ok"}
GET /docs -> Swagger
GET /openapi.json -> Contrato OpenAPI
POST /api/registro -> Registra usuario demo (201)
POST /api/token -> Devuelve token mock
POST /api/tableros -> Crea tablero (201)
GET /api/tableros -> Lista tableros
POST /api/tableros/{id}/tareas -> Crea tarea en un tablero (201)
GET /api/tableros/{id}/tareas -> Lista tareas de un tablero
DELETE /api/tareas/{id} -> Elimina tarea (204)

En este hito se usa un usuario fijo (usuario_id = 1). La autenticación real llega en el Hito 2.

## 5. Cómo probar
pytest proyecto_integrador/tests/test_hito1.py -v

Son 8 pruebas HTTP en verde:
1. Crear tablero válido -> 201
2. Crear tablero inválido -> 422
3. Listar tableros -> 200
4. Crear tarea válida -> 201
5. Crear tarea en tablero inexistente -> 404
6. Listar tareas del tablero -> 200
7. Eliminar tarea y consultarla -> 204 y luego 404
8. Verbo no permitido -> 405

## Tag
v0.1-hito1
