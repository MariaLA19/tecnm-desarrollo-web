# Bitácora de la Sesión 30 — Hito 3: API Persistente con ORM, Migraciones y Blindaje OWASP

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu Hito 3 completo se verá así

 VERIFICACIÓN DEL RESULTADO · 5 casos · app.py

✅ Crear un libro persistente
✅ Listar los libros persistidos
✅ La búsqueda resiste inyección
✅ CORS autoriza el origen permitido
✅ El healthcheck responde

RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

VERIFICACIÓN DEL RESULTADO · 2 comprobaciones · app.py

✅ Hay persistencia real
✅ CORS está configurado

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

RESUMEN: 5/5 casos correctos. ¡Hito 3 listo!


## 2. Criterios de aceptación

- [x] Crear un libro persistente → HTTP 201
- [x] Listar los libros persistidos → HTTP 200
- [x] La búsqueda resiste inyección → HTTP 200
- [x] CORS autoriza el origen permitido → HTTP 200
- [x] El healthcheck responde → HTTP 200
- [x] Hay persistencia real
- [x] CORS está configurado


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + sqlite3 + CORSMiddleware en Google Colab, Python 3, base de datos biblioteca.db. |
| **Rol** | Asistente técnico como arquitecto backend que integra persistencia, búsqueda segura y blindaje OWASP para cerrar el Hito 3. |
| **Especificación** | POST /api/libros con {"titulo": "Rayuela", "anio": 1963} → 201 con {"id": 1, "titulo": "Rayuela", "anio": 1963}. GET /api/libros → 200 con {"libros": [{"id": 1, "titulo": "Rayuela", "anio": 1963}]}. GET /api/libros/buscar?titulo=' OR '1'='1 → 200 con {"libros": []}. GET /api/libros con Origin: https://app.ejemplo.com → 200 con access-control-allow-origin: https://app.ejemplo.com. GET /health → 200 con {"status": "ok"}. La búsqueda usa consulta parametrizada con ?. CORS solo permite https://app.ejemplo.com. |
| **Output** | Archivo app.py completo, listo para pegar en la celda %%writefile de Colab. |


### Prompt que utilicé

Ayúdame a completar la Sesión 30, Hito 3. Dame el app.py completo, que guarde libros en SQLite en biblioteca.db, que POST /api/libros cree y regrese 201, que GET /api/libros liste, que GET /api/libros/buscar use consulta parametrizada y resista inyección, que CORS solo autorice https://app.ejemplo.com, y que GET /health regrese {"status": "ok"}.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí un solo archivo app.py con sqlite3, una tabla libros con id autoincremental, titulo y anio, y una función conectar() que crea la tabla si no existe, porque así la persistencia sobrevive al reinicio sin depender de SQLAlchemy.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde dejé que CORS validara el origen y que la búsqueda usara parámetro ? en vez de concatenar texto. A la lógica de negocio dejé insertar, listar y buscar los libros en la base de datos.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, migraría a SQLAlchemy + Alembic para tener migraciones versionadas, y pondría la URL de la base de datos y los orígenes CORS en variables de entorno por ambiente.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno, la primera corrida ya salió en verde, tanto los 5 casos HTTP como las 2 comprobaciones de archivo.

- ¿Qué aprendiste al corregirlo?
Aprendí que un hito se prueba completo, no por partes, y que una consulta parametrizada convierte el payload ' OR '1'='1 en un texto de búsqueda que no encuentra nada, en vez de romper la base de datos.

- ¿Qué harías distinto la próxima vez?
La próxima vez ejecutaría primero la celda que limpia biblioteca.db, para asegurar que el id empieza en 1 y que la persistencia se prueba desde cero.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion30/sesion30_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion30.html
- **Tag:** v0.3-hito3

---
**Firma digital:** MariaLA19
