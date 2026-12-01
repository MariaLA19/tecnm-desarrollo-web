# Bitácora de la Sesión 27 — Blindaje OWASP: Prevención Total de SQL Injection (SQLi)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu búsqueda segura se verá así

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

✅ Una búsqueda normal encuentra un libro
✅ El payload de inyección no devuelve toda la tabla
✅ El acceso por id sigue funcionando

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

VERIFICACIÓN DEL RESULTADO · 1 caso · app.py

✅ La consulta usa parámetros

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] Una búsqueda normal encuentra un libro → HTTP 200
- [x] El payload de inyección no devuelve toda la tabla → HTTP 200
- [x] El acceso por id sigue funcionando → HTTP 200
- [x] La consulta usa parámetros


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + SQLite biblioteca.db en Google Colab, Python 3. |
| **Rol** | Asistente técnico como arquitecto backend que implementa búsquedas seguras con consultas parametrizadas para prevenir SQL Injection. |
| **Especificación** | GET /api/libros/buscar?titulo=Cien → 200 con {"libros": [{"id": 1, "titulo": "Cien años de soledad"}]}. GET /api/libros/buscar?titulo=' OR '1'='1 → 200 con {"libros": []}, no devuelve toda la tabla. GET /api/libros/1 → 200 con {"id": 1, "titulo": "Cien años de soledad"}. Si el libro no existe → 404. La consulta usa el marcador ? con parámetros, nunca concatenación de cadenas. Siembra exacta: libro 1, "Cien años de soledad"; libro 2, "Rayuela". |
| **Output** | Archivo app.py completo, listo para pegar en la celda %%writefile de Colab. |


### Prompt que utilicé

Ayúdame a completar la Sesión 27. Dame el app.py completo con búsqueda de libros, que GET /api/libros/buscar?titulo=... busque por coincidencia con consulta parametrizada, que el payload ' OR '1'='1 no devuelva toda la tabla, que GET /api/libros/{id} siga funcionando, y que siembre exactamente Cien años de soledad con id 1 y Rayuela con id 2.


## 4. Decisiones de diseño
- **¿Qué estructura elegiste y por qué?**
Elegí un solo archivo app.py con SQLite directo usando sqlite3 y consultas con el marcador ?, porque el contrato pedía demostrar que el payload se trata como texto y no como instrucción.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**
En el borde validé que el id exista y regresé 404 si no existe. A la lógica de negocio dejé la búsqueda con LIKE y parámetro, y el armado de la respuesta con la lista de libros.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**
Si mañana otro equipo consumiera mi API, usaría SQLAlchemy con parámetros nombrados, agregaría paginación en la búsqueda y limitaría la longitud del texto de búsqueda.


## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**
Ninguno, la primera corrida ya salió en verde.

- **¿Qué aprendiste al corregirlo?**
Aprendí que el orden de las rutas importa: /api/libros/buscar debe ir antes que /api/libros/{id}, porque si no FastAPI confunde la palabra "buscar" con un id, y que el marcador ? separa la estructura de la consulta de los datos.

- **¿Qué harías distinto la próxima vez?**
La próxima vez probaría primero el payload malicioso antes que la búsqueda normal, para asegurar que la consulta realmente está blindada.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion27/sesion27_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion27.html

---
**Firma digital:** MariaLA19
