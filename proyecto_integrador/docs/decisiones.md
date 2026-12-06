# Decisiones de Diseño - Hito 1 - Veterinaria "Huellitas"

Equipo: Martha, Fernanda, Ismael
Dominio: Mascota (1) -> Cita (N)
Qué construí: API en FastAPI para registrar mascotas y sus citas. Una mascota puede tener muchas citas, una cita pertenece a una sola mascota.

## 1. Decisiones de diseño

### 1.1 Dominio elegido
Elegimos Veterinaria porque es un caso real y fácil de entender.
- **Mascota:** id, nombre, especie, raza, edad, dueño
- **Cita:** id, mascota_id, motivo, fecha, estado
- Relación: Una mascota puede tener muchas citas.

### 1.2 Stack
- **Lenguaje:** Python
- **Framework:** FastAPI
- **Servidor:** Uvicorn
- **Pruebas:** pytest + TestClient
- Elegimos FastAPI porque genera la documentación sola y valida los datos con Pydantic.

### 1.3 Persistencia
En este hito usamos almacenamiento en memoria (diccionarios de Python).
La base de datos con SQLite llega en el Hito 2. Así nos enfocamos primero en que la API funcione.

### 1.4 Usuario fijo
Usamos un usuario fijo con `usuario_id = 1`.
La autenticación con JWT llega en el Hito 2.

### 1.5 Códigos de estado
- 200: Consulta correcta
- 201: Mascota o cita creada
- 204: Cita eliminada
- 404: Mascota o cita no existe
- 405: Método no permitido
- 422: Datos inválidos

### 1.6 Validación
Validamos con Pydantic que la mascota tenga nombre y especie, y que la cita tenga motivo y fecha. Si falta algo, FastAPI regresa 422.

## 2. Qué NO se construyó en este hito
- No hay base de datos (se usa memoria)
- No hay login / JWT
- No hay frontend conectado
- No se puede crear una cita sin una mascota que exista

## 3. Alternativas consideradas
Pensamos en usar Flask, pero elegimos FastAPI porque es más rápido para validar y documentar. Pensamos en guardar en archivos JSON, pero mejor usamos diccionarios en memoria para el Hito 1.
