# Bitácora de la Sesión 33 — Servidores ASGI / WSGI en Producción (Uvicorn / Nginx)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu configuración de producción se verá así

VERIFICACIÓN DEL RESULTADO · 3 comprobaciones

✅ Gunicorn usa la fórmula de workers
✅ Nginx hace proxy y limita el cuerpo
✅ Arranque de producción sin reload

RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!

VERIFICACIÓN DEL RESULTADO · 1 comprobaciones

✅ La fórmula de workers es la esperada

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] Gunicorn usa la fórmula de workers
- [x] Nginx hace proxy y limita el cuerpo
- [x] Arranque de producción sin reload
- [x] La fórmula de workers es la esperada


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + Google Colab, Gunicorn + Uvicorn + Nginx en producción, sin reload. |
| **Rol** | Asistente técnico como ingeniera backend que configura el servidor para producción de la API de libros. |
| **Especificación** | gunicorn_conf.py con workers = 2 * cpu_count() + 1 y worker_class UvicornWorker, bind 0.0.0.0:8000. nginx.conf con listen 80, proxy_pass a 127.0.0.1:8000, gzip on y client_max_body_size. start.sh arranca con gunicorn y no contiene --reload. |
| **Output** | Tres archivos completos, listos para pegar en celdas %%writefile de Colab: gunicorn_conf.py, nginx.conf y start.sh. |


### Prompt que utilicé

Ayúdame a completar la Sesión 33. Dame gunicorn_conf.py, nginx.conf y start.sh completos, donde gunicorn_conf.py use workers = 2 * cpu_count() + 1 y UvicornWorker, nginx.conf tenga proxy_pass a 127.0.0.1:8000, gzip on, listen 80 y client_max_body_size, y start.sh arranque con gunicorn sin reload.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí la arquitectura Nginx -> Gunicorn -> Uvicorn, porque Nginx absorbe la red y Gunicorn atiende la aplicación con varios workers.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé con Nginx el límite del cuerpo con client_max_body_size y el proxy_pass, y dejé a la lógica de negocio lo de los libros y las rutas de la API.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, les dejaría claro que en producción nunca se usa reload, solo en desarrollo, y les documentaría el puerto 80 de Nginx y el 8000 de Gunicorn para que no se confundan.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno, la primera corrida ya salió en verde.

- ¿Qué aprendiste al corregirlo?
Aprendí que en producción no se pone un número fijo de workers, se calcula con la fórmula 2 * CPU + 1 para equilibrar CPU e I/O.

- ¿Qué harías distinto la próxima vez?
La próxima vez revisaría desde el inicio que cada archivo tenga todas las palabras que pide la verificación, antes de correrla.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion33/sesion33_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion33.html

---
**Firma digital:** MariaLA19
