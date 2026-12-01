# Bitácora de la Sesión 24 — Migraciones de Base de Datos con Alembic / Phinx

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** La migración crea la tabla libros con upgrade y la elimina con downgrade, sin borrar datos de otras tablas.

Salida de la verificación:

[1/1] La migración crea y revierte la tabla libros
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

[3/3] El modelo Libro existe
[3/3] Alembic está configurado
[3/3] Env.py conoce los metadatos
RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!

$ alembic upgrade head
INFO [alembic.runtime.migration] Running upgrade -> 0001, crear tabla libros

$ alembic downgrade base
INFO [alembic.runtime.migration] Running downgrade 0001 -> base
(la tabla libros ya no existe)

## 2. Criterios de aceptación

- [x] El modelo Libro existe
- [x] Alembic está configurado
- [x] Env.py conoce los metadatos
- [x] La migración crea y revierte la tabla libros

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Python 3 en Google Colab, FastAPI, SQLAlchemy + Alembic, SQLite biblioteca.db |
| **Rol** | Asistente técnico para generar migración versionada con Alembic |
| **Especificación** | modelos.py con Libro(id, titulo, anio). migrations/versions/0001_crear_libros.py con revision="0001", down_revision=None, upgrade() usa op.create_table("libros"), downgrade() usa op.drop_table("libros"). alembic.ini apunta a sqlite:///biblioteca.db y script_location = migrations. env.py usa target_metadata = Base.metadata |
| **Output** | Código listo para pegar en celdas %%writefile de Colab, sin explicaciones extra |

### Prompt que utilicé

Ayúdame a completar la Sesión 24 de Alembic. Dame el código completo para modelos.py, env.py y la migración 0001 que cree la tabla libros con id, titulo y anio, y que se pueda revertir con downgrade.

## 4. Decisiones de diseño

- Elegí separar el modelo ORM en modelos.py y la migración en migrations/versions/, para que el modelo describa el estado y la migración describa el cambio.
- Usé Mapped y mapped_column de SQLAlchemy 2.0 porque es la forma moderna y más clara.
- En la migración puse titulo como String(80) y nullable=False, igual que pedía el contrato, y id como llave primaria.
- Si mañana otro equipo consumiera mi API, dejaría las migraciones como única forma de cambiar el esquema, nunca usaría create_all() en producción, para no perder datos.

## 5. Errores, hallazgos y correcciones

- ¿Qué caso falló primero? Falló Alembic está configurado porque no existía el archivo alembic.ini. Había corrido la celda de crear carpetas pero no la celda de %%writefile alembic.ini.
- ¿Qué aprendí al corregirlo? Que en Colab cada archivo se crea solo cuando se corre su celda. Aunque el código se vea en el cuaderno, si no le doy Run, el archivo no existe y la verificación falla.
- ¿Qué haría distinto la próxima vez? Correr las celdas en orden de arriba a abajo y verificar que cada una diga Writing... antes de correr la verificación.

## 6. Evidencia

- **Commit:** [enlace al commit]
- **Cuaderno ejecutado:** [enlace al cuaderno en tu fork]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion24.html

---
**Firma digital:** [Tu usuario de GitHub]
