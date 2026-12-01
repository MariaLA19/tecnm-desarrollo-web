# Bitácora de la Sesión 26 — Transacciones ACID, Aislamiento y Rollback

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu préstamo transaccional se verá así

VERIFICACIÓN DEL RESULTADO · 5 casos · app.py

✅ El libro inicia con un ejemplar
✅ El primer préstamo se completa
✅ El stock quedó en cero
✅ El segundo préstamo falla con 409
✅ El stock no quedó negativo

RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

VERIFICACIÓN DEL RESULTADO · 1 caso · app.py

✅ La operación usa una transacción

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El libro inicia con un ejemplar → HTTP 200
- [x] El primer préstamo se completa → HTTP 201
- [x] El stock quedó en cero → HTTP 200
- [x] El segundo préstamo falla con 409 → HTTP 409
- [x] El stock no quedó negativo → HTTP 200
- [x] La operación usa una transacción


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + SQLAlchemy + SQLite biblioteca.db en Google Colab, Python 3. |
| **Rol** | Asistente técnico como arquitecto backend que implementa préstamos con transacciones ACID para que el stock nunca quede inconsistente. |
| **Especificación** | GET /api/libros/{id} → 200 con {"id": 1, "titulo": "Rayuela", "ejemplares": 1}. POST /api/prestamos con {"libro_id": 1, "usuario": "ana"} → 201 con {"prestamo_id": 1, "libro_id": 1, "quedan": 0}. Segundo POST /api/prestamos con {"libro_id": 1, "usuario": "luis"} → 409 con error "sin ejemplares" y el stock queda en 0, no baja a -1. GET /api/libros/1 después del préstamo → 200 con {"ejemplares": 0}. Si el libro no existe → 404. La operación usa commit y rollback. Siembra exacta: libro 1, "Rayuela", con 1 ejemplar. |
| **Output** | Archivo app.py completo, listo para pegar en la celda %%writefile de Colab. |


### Prompt que utilicé

Ayúdame a completar la Sesión 26. Dame el app.py completo con libros y préstamos, que GET /api/libros/{id} muestre los ejemplares, que POST /api/prestamos descuente un ejemplar y registre el préstamo en una sola transacción, que si no hay ejemplares responda 409 y no modifique el stock, y que siembre exactamente el libro 1, Rayuela, con 1 ejemplar.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí un solo archivo app.py con dos modelos relacionados: Libro con relationship a Prestamo, y Prestamo con ForeignKey libro_id y relationship a Libro, porque el contrato solo pedía ese archivo.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé que el libro exista y regresé 404 si no existe. A la lógica de negocio dejé validar que ejemplares > 0, descontar el stock, registrar el préstamo, hacer commit si todo sale bien y rollback si falla.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, separaría en models.py, database.py y routers/, y agregaría autenticación para saber qué usuario hace el préstamo sin mandarlo en el cuerpo.



## 5. Errores, hallazgos y correcciones
- ¿Qué caso de la verificación falló primero?
El segundo préstamo falla con 409, porque al principio regresé return {"error": "sin ejemplares"}, 409 y en FastAPI eso no cambia el código de estado, se quedaba en 201.

- ¿Qué aprendiste al corregirlo?
Aprendí que en FastAPI para cambiar el código de error se usa raise HTTPException(status_code=409), no se regresa una tupla, y que el rollback debe hacerse antes de lanzar la excepción para no dejar la transacción abierta.

- ¿Qué harías distinto la próxima vez?
La próxima vez usaría HTTPException desde la primera versión para todos los errores y probaría el caso de error antes de dar por terminado el caso de éxito.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion26/sesion26_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion26.html

---
**Firma digital:** MariaLA19
