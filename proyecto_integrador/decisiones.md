# Decisiones de Diseño - Hito 1 - Veterinaria "Huellitas"

## 1. Dominio elegido
Mascota (1) -> Cita (N)
Una mascota puede tener muchas citas. Se eligió porque es un caso real de una veterinaria y es fácil de probar con la API.

## 2. Stack
- Lenguaje: Python
- Framework: FastAPI
- Servidor: Uvicorn
- Pruebas: pytest + TestClient de FastAPI
- Documentación: Swagger automático en /docs y OpenAPI en /openapi.json

## 3. Persistencia
En este hito se usa almacenamiento en memoria (diccionarios de Python).
No se usa base de datos todavía porque el Hito 1 pide probar el contrato y los códigos de estado, no la persistencia real. La base de datos llega en el Hito 2.

## 4. Usuario fijo
Se usa un usuario fijo con usuario_id = 1 para todas las mascotas.
Se hizo así porque el Hito 1 no pide autenticación todavía. La autenticación con JWT llega en el Hito 2.

## 5. Códigos de estado
- 200: Consulta correcta
- 201: Mascota o cita creada correctamente
- 204: Cita eliminada, sin contenido que devolver
- 404: Mascota o cita no existe
- 405: Método no permitido (por ejemplo, hacer PUT a una ruta que no lo soporta)
- 422: Datos inválidos, faltan campos obligatorios o están mal escritos

## 6. Validación
Se valida con Pydantic que la mascota tenga nombre y especie, y que la cita tenga motivo y fecha. Si falta algo, FastAPI devuelve 422 automáticamente.

## 7. Estructura del proyecto
- src/main.py: Crea la app y las rutas
- src/models.py: Modelos Pydantic
- src/store.py: Guardado en memoria
- tests/test_hito1.py: 8 pruebas HTTP

## 8. Qué NO se hizo en este hito
- No hay base de datos
- No hay login / JWT
- No hay frontend conectado, solo se prueba por Swagger y pytest
