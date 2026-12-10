# Bitácora de la Sesión 40 — Hito 4: Demostración API Full-Stack en Producción con SPA

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 10/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu demostración final se verá así

VERIFICACIÓN DEL RESULTADO · 9 casos · app.py
✅ 01. El sistema está sano
✅ 02. Se crea un libro persistente
✅ 03. El libro se lista
✅ 04. El usuario se autentica
✅ 05. El usuario consulta su perfil
✅ 06. El usuario no entra al panel admin
✅ 07. El administrador sí entra
✅ 08. El administrador consulta el panel
✅ 09. CORS autoriza al cliente
RESULTADO: 9/9 casos correctos. ¡Resultado logrado!

✅ Cliente SPA presente
✅ El cliente consume la API
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El sistema está sano → HTTP 200
- [x] Se crea un libro persistente → HTTP 201
- [x] El libro se lista → HTTP 200
- [x] El usuario se autentica → HTTP 200
- [x] El usuario consulta su perfil → HTTP 200
- [x] El usuario no entra al panel admin → HTTP 403
- [x] El administrador sí entra → HTTP 200
- [x] El administrador consulta el panel → HTTP 200
- [x] CORS autoriza al cliente → HTTP 200
- [x] Cliente SPA presente
- [x] El cliente consume la API


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI en Colab, Python 3.13.18, SQLite biblioteca.db |
| **Rol** | API full-stack que integra persistencia, autenticación, roles, CORS, salud y cliente SPA |
| **Especificación** | GET /health -> 200 {status: ok}. POST /api/libros -> 201 {id, titulo}. GET /api/libros -> 200 {libros}. POST /api/token ana/secreta y admin/admin123 -> 200 {access_token}. GET /api/perfil con Bearer -> 200. GET /api/admin/panel con ana -> 403, con admin -> 200. OPTIONS /api/libros con Origin https://app.ejemplo.com -> 200 y access-control-allow-origin https://app.ejemplo.com |
| **Output** | JSON sin secretos ni rutas internas, y SPA con index.html y app.js que consume la API con fetch |


### Prompt que utilicé

Ayúdame a integrar en FastAPI persistencia con SQLite, login con token y roles admin/user, panel admin con 403 para user y 200 para admin, CORS solo para https://app.ejemplo.com, health y un cliente SPA que consuma la API con fetch.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
> Elegí un solo archivo app.py con SQLite en biblioteca.db, más index.html y app.js para la SPA, porque el contrato solo pedía esas 3 rutas principales y así todo queda junto y fácil de verificar en Colab. La tabla libros tiene id autoincremental, titulo y anio para que los libros se conserven entre peticiones.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
> En el borde validé el token Bearer en el header Authorization y que el JSON trajera usuario y password. A la lógica de negocio le dejé revisar la contraseña, generar el token con secrets.token_hex, guardar el rol en el diccionario de tokens y decidir si el panel era 403 o 200 según el rol.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
> Les documentaría que el token se manda como Bearer, que CORS solo autoriza a https://app.ejemplo.com y que el panel admin es solo para admin. También cambiaría los tokens en memoria por JWT y agregaría más métricas en /health.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
> El que más me costó fue CORS y el panel admin con 403, porque al principio pensé que con poner allow_origins=["*"] ya pasaba CORS, pero la verificación pedía que fuera exactamente https://app.ejemplo.com y que no fuera *.

- ¿Qué aprendiste al corregirlo?
> Aprendí que CORS no es solo activar el middleware, hay que poner el origen exacto, si no el navegador lo rechaza aunque el servidor responda. Y que hay que distinguir entre 401 no autorizado y 403 prohibido según el rol.

- ¿Qué harías distinto la próxima vez?
> La próxima vez voy a revisar primero los headers y el código de estado que espera el verificador, no solo el cuerpo de la respuesta, antes de decir que ya funciona.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion40/sesion40_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion40.html

---
**Firma digital:** MariaLA19
