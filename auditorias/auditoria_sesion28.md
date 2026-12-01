# Bitácora de la Sesión 28 — Blindaje Web: Cross-Origin Resource Sharing (CORS)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu CORS se verá así

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

✅ El origen autorizado recibe permiso
✅ El preflight autoriza el método
✅ Un origen desconocido no recibe permiso

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

VERIFICACIÓN DEL RESULTADO · 1 caso · app.py

✅ Se usa el middleware CORS

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El origen autorizado recibe permiso → HTTP 200
- [x] El preflight autoriza el método → HTTP 200
- [x] Un origen desconocido no recibe permiso → HTTP 200
- [x] Se usa el middleware CORS


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + CORSMiddleware en Google Colab, Python 3. |
| **Rol** | Asistente técnico como arquitecto backend que configura CORS con lista blanca para que solo el origen autorizado pueda consumir la API desde el navegador. |
| **Especificación** | GET /api/libros con Origin: https://app.ejemplo.com → 200 con access-control-allow-origin: https://app.ejemplo.com y {"libros": []}. OPTIONS /api/libros con Origin: https://app.ejemplo.com y Access-Control-Request-Method: POST → 200 con access-control-allow-methods que incluye POST. GET /api/libros con Origin: https://sitio-malicioso.com → 200 pero sin access-control-allow-origin. Se permiten métodos GET, POST y OPTIONS. Se permiten encabezados Content-Type y Authorization. Solo está autorizado https://app.ejemplo.com, nunca *. |
| **Output** | Archivo app.py completo, listo para pegar en la celda %%writefile de Colab. |


### Prompt que utilicé

Ayúdame a completar la Sesión 28. Dame el app.py completo con CORSMiddleware, que solo autorice el origen https://app.ejemplo.com, que permita métodos GET, POST y OPTIONS y encabezados Content-Type y Authorization, que el preflight OPTIONS responda 200, y que un origen no autorizado no reciba access-control-allow-origin.


## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué?**
Elegí un solo archivo app.py con CORSMiddleware agregado con app.add_middleware y una ruta GET /api/libros que regresa {"libros": []}, porque el contrato solo pedía demostrar el permiso CORS y no datos reales.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**
En el borde dejé que el middleware CORS validara el origen antes de llegar a la ruta. A la lógica de negocio dejé solo regresar la lista vacía de libros.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**
Si mañana otro equipo consumiera mi API, sacaría la lista blanca a variables de entorno por ambiente, y agregaría el origen de producción y el de desarrollo por separado, sin usar nunca *.


## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**
Ninguno, la primera corrida ya salió en verde.

- **¿Qué aprendiste al corregirlo?**
Aprendí que el navegador es el que bloquea la respuesta si el origen no está autorizado, el servidor solo declara a quién autoriza, y que el preflight OPTIONS lo responde el middleware solo, sin necesidad de crear una ruta OPTIONS.

- **¿Qué harías distinto la próxima vez?**
La próxima vez revisaría primero que allow_origins no tenga *, porque en producción eso equivale a invitar a cualquiera, y probaría el origen malicioso antes que el autorizado.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion28/sesion28_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion28.html

---
**Firma digital:** MariaLA19
