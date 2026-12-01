# Bitácora de la Sesión 24 — Migraciones de Base de Datos con Alembic / Phinx

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu migración se verá así

    VERIFICACIÓN DEL RESULTADO · 3 casos · modelos.py, alembic.ini, migrations/env.py

    ✅ El modelo Libro existe
    ✅ Alembic está configurado
    ✅ Env.py conoce los metadatos

    RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!

    VERIFICACIÓN DEL RESULTADO · 1 caso · migrations/versions/0001_crear_libros.py

    ✅ La migración crea y revierte la tabla libros

    RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El modelo Libro existe
- [x] Alembic está configurado
- [x] Env.py conoce los metadatos
- [x] La migración crea y revierte la tabla libros


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + SQLAlchemy + Alembic en Google Colab, Python 3, base de datos SQLite biblioteca.db. Motor de verificación del repositorio del curso. |
| **Rol** | Asistente técnico como arquitecto backend que implementa una migración versionada sin borrar los datos. |
| **Especificación** | modelos.py con Libro(id, titulo, anio). alembic.ini con script_location = migrations y sqlalchemy.url = sqlite:///biblioteca.db. env.py con target_metadata = Base.metadata. migrations/versions/0001_crear_libros.py con revision = "0001", down_revision = None, upgrade() con op.create_table("libros"), downgrade() con op.drop_table("libros"). |
| **Output** | Archivos modelos.py, alembic.ini, migrations/env.py y migrations/versions/0001_crear_libros.py listos para pegar en celdas %%writefile de Colab. |


### Prompt que utilicé

Ayúdame a completar la Sesión 24 de Alembic. Dame el código completo para
modelos.py, env.py y la migración 0001 que cree la tabla libros con id,
titulo y anio, y que se pueda revertir con downgrade. Que alembic.ini
apunte a sqlite:///biblioteca.db y a la carpeta migrations.


## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué?**
Separé el modelo ORM en modelos.py y la migración en migrations/versions/0001_crear_libros.py, porque el modelo describe el estado y la migración describe el cambio. Así Alembic puede aplicar y revertir sin tocar el modelo. Usé SQLAlchemy 2.0 con Mapped y mapped_column, y en la migración String(80) para titulo, Integer para anio, e id como llave primaria.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**
En esta sesión no hubo endpoints, el borde fue el contrato de la migración: que upgrade() cree exactamente la tabla libros y que downgrade() deshaga exactamente lo mismo. A la lógica de migración dejé que env.py conecte el Base.metadata con Alembic para que el autogenerate y el upgrade sepan qué esquema deben crear.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**
Dejaría las migraciones como única forma de cambiar el esquema, nunca usaría create_all() en producción. Agregaría una migración por cada cambio, con su mensaje claro, y probaría siempre upgrade head y downgrade base antes de hacer commit.


## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**
  El de Alembic está configurado, esperaba que existiera alembic.ini y recibió que no existía el archivo. Salió 2/3 en vez de 3/3.

- **¿Qué aprendiste al corregirlo?**
  Que en Colab cada archivo se crea solo cuando se corre su celda. Yo había corrido la celda de mkdir -p migrations/versions pero no la celda de %%writefile alembic.ini, entonces el archivo no existía aunque el código se viera en el cuaderno.

- **¿Qué harías distinto la próxima vez?**
  Correr las celdas en orden de arriba a abajo y verificar que cada una diga Writing... antes de correr la verificación. No confiar en que el código se ve, sino en que el archivo ya quedó guardado.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion24/sesion24_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion24.html

---
**Firma digital:** MariaLA19
