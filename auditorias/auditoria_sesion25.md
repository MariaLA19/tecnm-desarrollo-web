# Bitácora de la Sesión 25 — Consultas Complejas, Joins y Carga Ansiosa (Eager Loading)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu consulta ansiosa se verá así

    VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

    ✅ Los autores llegan con sus libros
    ✅ Un autor concreto trae sus libros
    ✅ El listado de libros sigue disponible

    RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

    VERIFICACIÓN DEL RESULTADO · 1 caso · app.py

    ✅ Se usa carga ansiosa

    RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] Los autores llegan con sus libros → HTTP 200
- [x] Un autor concreto trae sus libros → HTTP 200
- [x] El listado de libros sigue disponible → HTTP 200
- [x] Se usa carga ansiosa


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + SQLAlchemy + SQLite biblioteca.db en Google Colab, Python 3. |
| **Rol** | Asistente técnico como arquitecto backend que implementa consultas con carga ansiosa para evitar el problema N+1. |
| **Especificación** | GET /api/autores → 200 con {"autores": [{"id": 1, "nombre": "Gabriel García Márquez", "libros": [{"id": 1, "titulo": "Cien años de soledad"}]}, {"id": 2, "nombre": "Julio Cortázar", "libros": [{"id": 2, "titulo": "Rayuela"}]}]}. GET /api/autores/{id} → 200 con un autor y sus libros, 404 si no existe. GET /api/libros → 200 con {"libros": [{"id": 1}, {"id": 2}]}. La consulta usa selectinload(Autor.libros). Siembra exacta: Gabriel García Márquez → Cien años de soledad; Julio Cortázar → Rayuela. |
| **Output** | Archivo app.py completo, listo para pegar en la celda %%writefile de Colab. |


### Prompt que utilicé

Ayúdame a completar la Sesión 25. Dame el app.py completo con autores y libros, que GET /api/autores devuelva todos los autores con sus libros anidados, GET /api/autores/{id} un autor con sus libros, GET /api/libros siga disponible, que use selectinload para evitar el N+1, y que siembre exactamente Gabriel García Márquez con Cien años de soledad y Julio Cortázar con Rayuela.


## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué?**
  Un solo archivo app.py con dos modelos relacionados: Autor con relationship a Libro, y Libro con ForeignKey autor_id y relationship a Autor, porque el contrato solo pedía ese archivo.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**
  En el borde validé que el id exista y regresé 404 si no existe. A la lógica de negocio dejé la consulta con selectinload(Autor.libros) y el armado de la respuesta con los libros anidados.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**
  Separaría en models.py, database.py y routers/, y agregaría paginación en GET /api/autores.


## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**
Ninguno, la primera corrida ya salió en verde.

- **¿Qué aprendiste al corregirlo?**
Que sembrar los datos exactos al crear la base y usar selectinload desde la primera versión evita tener que corregir después.

- **¿Qué harías distinto la próxima vez?**
Probar primero con la base limpia, borrando biblioteca.db, para asegurar que la siembra se hace sola al importar app.py.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion25/sesion25_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion25.html

---
**Firma digital:** MariaLA19
