# Bitácora de la Sesión 31 — Contenedorización Básica con Docker y Dockerfiles

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu imagen se construirá y ejecutará así

VERIFICACIÓN DEL RESULTADO · 4 comprobaciones · Dockerfile / .dockerignore / requirements.txt

✅ Dockerfile reproducible y sin secretos
✅ Usuario sin privilegios y arranque con uvicorn
✅ Contexto de construcción limpio
✅ Dependencias declaradas

RESULTADO: 4/4 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] Dockerfile reproducible y sin secretos
- [x] Usuario sin privilegios y arranque con uvicorn
- [x] Contexto de construcción limpio
- [x] Dependencias declaradas


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + Docker en Google Colab, Python 3.11-slim, imagen biblioteca-api, puerto 8000. |
| **Rol** | Asistente técnico como ingeniero DevOps que empaqueta la API de libros en una imagen pequeña, reproducible y segura. |
| **Especificación** | FROM python:3.11-slim. WORKDIR /app. COPY requirements.txt . antes de COPY . . RUN pip install --no-cache-dir -r requirements.txt. Crear usuario appuser con useradd y USER appuser. EXPOSE 8000. CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]. .dockerignore excluye .git, __pycache__ y .env. Dockerfile no tiene COPY .env, ni USER root, ni ENV SECRET. requirements.txt declara fastapi y uvicorn[standard]. |
| **Output** | Tres archivos completos, listos para pegar en celdas %%writefile de Colab: requirements.txt, Dockerfile y .dockerignore. |


### Prompt que utilicé

Ayúdame a completar la Sesión 31. Dame el Dockerfile, el .dockerignore y el requirements.txt completos, con base python:3.11-slim, que copie e instale requirements.txt antes de copiar el código, que cree y use el usuario appuser, que arranque con uvicorn en el puerto 8000, y que .dockerignore excluya .git, __pycache__ y .env, sin copiar .env ni secretos.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí un Dockerfile en capas: primero la base python:3.11-slim, luego COPY requirements.txt + RUN pip install, y al final COPY . . + USER appuser, porque así Docker reutiliza la capa de dependencias cuando solo cambia el código.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde de la imagen validé que no entraran secretos ni basura con .dockerignore, y que el contenedor no corriera como root. A la lógica de negocio dejé que app.py siguiera sirviendo /api/libros y /health igual que en el Hito 3.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, fijaría las versiones exactas en requirements.txt, usaría un build multietapa para hacer la imagen más pequeña, y agregaría un HEALTHCHECK con curl a /health.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno, la primera corrida ya salió en verde.

- ¿Qué aprendiste al corregirlo?
Aprendí que el orden importa en Docker: copiar requirements.txt antes que el código aprovecha la caché, y que USER appuser evita que el contenedor corra como root.

- ¿Qué harías distinto la próxima vez?
La próxima vez revisaría primero que .dockerignore realmente excluya .env, porque un secreto que entra a la imagen ya no se puede borrar solo borrando el archivo.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion31/sesion31_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion31.html

---
**Firma digital:** MariaLA19
