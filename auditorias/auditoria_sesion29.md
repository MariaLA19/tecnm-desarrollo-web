# Bitácora de la Sesión 29 — Protección Anti-CSRF y Cookies HttpOnly / SameSite

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu protección CSRF se verá así

> VERIFICACIÓN DEL RESULTADO · 4 casos · app.py
>
> ✅ El login emite una cookie HttpOnly y SameSite
> ✅ El logout sin token se rechaza
> ✅ El token CSRF se obtiene
> ✅ El logout con token funciona
>
> RESULTADO: 4/4 casos correctos. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El login emite una cookie HttpOnly y SameSite → HTTP 200
- [x] El logout sin token se rechaza → HTTP 403
- [x] El token CSRF se obtiene → HTTP 200
- [x] El logout con token funciona → HTTP 204


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI en Google Colab, Python 3, cookies y encabezados HTTP. |
| **Rol** | Asistente técnico como arquitecto backend que protege acciones sensibles con cookie HttpOnly + SameSite y token anti-CSRF. |
| **Especificación** | POST /api/login con {"usuario": "ana", "password": "secreta"} → 200 con Set-Cookie: session=...; HttpOnly; SameSite=Lax. Si las credenciales son incorrectas → 401. GET /api/csrf → 200 con {"csrf_token": "..."}. POST /api/logout sin X-CSRF-Token o con token incorrecto → 403. POST /api/logout con X-CSRF-Token correcto → 204 sin contenido. |
| **Output** | Archivo app.py completo, listo para pegar en la celda %%writefile de Colab. |


### Prompt que utilicé

Ayúdame a completar la Sesión 29. Dame el app.py completo, que POST /api/login con ana y secreta emita una cookie session HttpOnly y SameSite=Lax, que GET /api/csrf devuelva un csrf_token, que POST /api/logout sin token o con token incorrecto responda 403, y que con el token correcto en X-CSRF-Token responda 204.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?

> Elegí un solo archivo app.py con un token CSRF generado una vez al arrancar la app con secrets.token_hex(16), porque así el mismo token que entrega GET /api/csrf es el que valida POST /api/logout.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?

> En el borde validé las credenciales en el login y el encabezado X-CSRF-Token en el logout. A la lógica de negocio dejé emitir la cookie, entregar el token y regresar 204 cuando el token es correcto.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

> Si mañana otro equipo consumiera mi API, guardaría un token CSRF distinto por sesión en el servidor, lo rotaría después de cada logout, y agregaría SameSite=Lax junto con Secure en producción.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?

> Ninguno, la primera corrida ya salió en verde.

- ¿Qué aprendiste al corregirlo?

> Aprendí que la cookie demuestra quién eres, pero el token demuestra que la acción la pediste tú, y que HttpOnly evita que JavaScript lea la cookie, por eso el token se entrega en el cuerpo y se reenvía en un encabezado.

- ¿Qué harías distinto la próxima vez?

> La próxima vez probaría primero el logout sin token, para asegurar que la acción sensible realmente está bloqueada antes de probar que con token sí funciona.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion29/sesion29_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion29.html

---
**Firma digital:** MariaLA19
