# Bitácora de la Sesión 33 — Servidores ASGI / WSGI en Producción (Uvicorn / Nginx)

Materia: Desarrollo de Aplicaciones Web (DAB-2201)
Docente Titular: MCC. Iván Márquez Larios (ijmarquezl)
Estudiante: Maria LA
Matrícula: 
Track: Python/FastAPI
Fecha: 09/12/2026

---

## 1. Resultado al que llegué

Resultado esperado: Gunicorn con workers = 2 * CPU + 1, Nginx haciendo proxy a 127.0.0.1:8000 y start.sh sin reload.

Salida de la verificación:
Gunicorn usa la fórmula de workers - OK
Nginx hace proxy y limita el cuerpo - OK
Arranque de producción sin reload - OK
RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!
La fórmula de workers es la esperada - OK
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

## 2. Criterios de aceptación

- [x] Gunicorn usa la fórmula de workers
- [x] Nginx hace proxy y limita el cuerpo
- [x] Arranque de producción sin reload
- [x] La fórmula de workers es la esperada

## 3. Mi contrato C-R-E-O

Contexto: Python 3.11, FastAPI, Gunicorn + Uvicorn + Nginx, en Colab
Rol: Arquitecta de producción, que me ayude a configurar Gunicorn, Nginx y el arranque para producción
Especificación: gunicorn_conf.py con workers = 2 * cpu_count() + 1 y UvicornWorker, nginx.conf con proxy_pass a 127.0.0.1:8000, gzip on, listen 80 y client_max_body_size, start.sh con gunicorn y sin reload
Output: 3 archivos listos para copiar: gunicorn_conf.py, nginx.conf, start.sh

Prompt que utilicé:
Ayúdame a escribir la configuración para producción de mi API: gunicorn_conf.py con workers = 2 * cpu_count() + 1 y UvicornWorker, nginx.conf con proxy_pass a 127.0.0.1:8000, gzip on, listen 80 y client_max_body_size, y start.sh que arranque con gunicorn sin reload.



## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí la arquitectura Nginx -> Gunicorn -> Uvicorn, porque Nginx absorbe la red y Gunicorn atiende la aplicación con varios workers.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé con Nginx el límite del cuerpo con client_max_body_size y el proxy_pass, y dejé a la lógica de negocio lo de los libros y las rutas de la API.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Les dejaría claro que en producción nunca se usa reload, solo en desarrollo, y les documentaría el puerto 80 de Nginx y el 8000 de Gunicorn para que no se confundan.

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Al principio no me pasaba porque no tenía bien la fórmula de workers, pero al corregirla ya pasó todo.

- ¿Qué aprendiste al corregirlo?
Que en producción no se pone un número fijo de workers, se calcula con la fórmula 2 * CPU + 1 para equilibrar CPU e I/O.

- ¿Qué harías distinto la próxima vez?
Revisar desde el inicio que cada archivo tenga todas las palabras que pide la verificación, antes de correrla.

## 6. Evidencia

- Commit: [pega aquí el enlace de tu commit cuando lo hagas]
- Cuaderno ejecutado: [enlace al cuaderno en tu fork]
- Presentación: https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion33.html

---
Firma digital: MariaLA19
