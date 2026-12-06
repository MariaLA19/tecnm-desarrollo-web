# Proyecto Integrador · Veterinaria "Huellitas"

Curso: Desarrollo de Aplicaciones Web (DAB-2201)
Equipo: Martha, Fernanda, Ismael
Dominio elegido: Mascota -> Cita
Repositorio: https://github.com/MariaLA19/tecnm-desarrollo-web
Docente: MCC. Iván Márquez Larios (ijmarquez1)

Guía oficial del proyecto: GUIA.md

## 1. ¿Qué resuelve?
Huellitas ayuda a una veterinaria a organizar a sus mascotas y sus citas.
Antes todo se anotaba en papel y se perdían las citas. Ahora se registra la mascota y se le agendan sus citas desde la API.

## 2. Alcance
- Entidad principal: Mascota
- Entidad hija: Cita
- Relación 1:N: Una Mascota puede tener muchas Citas

## 3. Cómo arrancar
cd proyecto_integrador
pip install -r requirements.txt
uvicorn src.main:app --reload
La API queda en: http://127.0.0.1:8000

## 4. Rutas principales
GET /health -> {"status":"ok"}
GET /docs -> Swagger
GET /openapi.json -> Contrato OpenAPI
GET /api/mascotas -> Lista mascotas
POST /api/mascotas -> Crea mascota (201)
GET /api/mascotas/{id}/citas -> Lista citas de una mascota
POST /api/mascotas/{id}/citas -> Crea cita (201)
DELETE /api/citas/{id} -> Elimina cita (204)
GET /api/citas/{id} -> Consulta cita

En este hito se usa un usuario fijo (usuario_id = 1). La autenticación real llega en el Hito 2.

## 5. Cómo probar
pytest proyecto_integrador/tests/test_hito1.py -v

Son 8 pruebas HTTP en verde:
1. Crear mascota válida -> 201
2. Crear mascota inválida -> 422
3. Listar mascotas -> 200
4. Crear cita válida -> 201
5. Crear cita en mascota inexistente -> 404
6. Listar citas de la mascota -> 200
7. Eliminar cita y consultarla -> 204 y luego 404
8. Verbo no permitido -> 405

## Tag
v0.1-hito1
