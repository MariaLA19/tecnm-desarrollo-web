# Bitácora de la Sesión 34 — Integración Frontend: Fetch API y JavaScript Asíncrono

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu cliente se verá así en el navegador

VERIFICACIÓN DEL RESULTADO · 2 comprobaciones

✅ El cliente usa fetch, valida la respuesta y autentica
✅ La página carga el cliente

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El cliente usa fetch, valida la respuesta y autentica
- [x] La página carga el cliente


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | JavaScript + HTML, Fetch API con async/await, en Google Colab, sin recargar la página. |
| **Rol** | Asistente técnico como ingeniera frontend que consume la API de libros con fetch y renderiza la lista. |
| **Especificación** | app.js con async function y fetch, validar respuesta.ok antes de hacer .json(), enviar token como Authorization: Bearer, usar JSON.stringify al enviar cuerpo, y renderizar en #lista. index.html con ul id="lista" y script src="app.js". |
| **Output** | Dos archivos completos, listos para pegar en celdas %%writefile de Colab: index.html y app.js. |


### Prompt que utilicé

Ayúdame a completar la Sesión 34. Dame index.html y app.js completos, donde app.js use async/await y fetch, valide respuesta.ok antes de .json(), envíe el token como Authorization: Bearer, use JSON.stringify para enviar, y renderice los libros en #lista.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí separar la petición de la renderización: una función cargarLibros() que hace el fetch y otra parte que crea los li y los pone en #lista, porque así puedo probar cada parte por separado.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé que respuesta.ok fuera true antes de leer el JSON, porque fetch no falla en un 404, y dejé a la lógica de negocio lo de crear los li con título y año.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, les pondría una función renderizarLibros() aparte, un mensaje de error visible en la página cuando falle el fetch, y usaría una constante API_URL para no repetir la ruta.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Primero me salió ModuleNotFoundError: No module named 'verificar', porque Colab se había reiniciado y había perdido el verificar.py.

- ¿Qué aprendiste al corregirlo?
Aprendí que si Colab se reinicia tengo que volver a correr la celda de preparación para descargar otra vez verificar.py, y que también tengo que fijarme que cada celda tenga su %%writefile correcto, porque había puesto app.js donde iba index.html.

- ¿Qué harías distinto la próxima vez?
La próxima vez voy a correr en orden: primero preparación, luego index.html, luego app.js y al final verificación, y revisar que no se me sobreescriba un archivo con el otro.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion34/sesion34_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion34.html

---
**Firma digital:** MariaLA19
