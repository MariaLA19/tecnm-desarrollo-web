# Bitácora de la Sesión 36 — Arquitectura Single Page Application (SPA) Ligera

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu SPA se verá así

VERIFICACIÓN DEL RESULTADO · 2 comprobaciones

✅ El ruteador escucha el hash y renderiza vistas
✅ La página contiene el contenedor y los enlaces

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El ruteador escucha el hash y renderiza vistas
- [x] La página contiene el contenedor y los enlaces


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | JavaScript + HTML, SPA ligera con rutas por hash, en Google Colab, sin recargar la página. |
| **Rol** | Asistente técnico como ingeniera frontend que hace un ruteador por hash para la SPA de libros. |
| **Especificación** | router.js con window.addEventListener hashchange, location.hash, ruta #/libros que muestra la lista, ruta #/libros/{id} que muestra el detalle, ruta desconocida que muestra 404, y renderRoute que pinta en #app. index.html con div id="app", a href="#/libros" y script src="router.js". |
| **Output** | Dos archivos completos, listos para pegar en celdas %%writefile de Colab: index.html y router.js. |


### Prompt que utilicé

Ayúdame a completar la Sesión 36. Dame index.html y router.js completos, donde router.js escuche hashchange, lea location.hash, tenga la ruta #/libros para la lista, #/libros/{id} para el detalle y 404 para lo demás, y renderice todo en #app sin recargar.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí una sola función renderRoute() que lee location.hash y decide qué vista pintar, porque así todo el ruteo queda en un solo lugar y es fácil de entender.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé que el hash fuera #/libros, #/libros/{id} o desconocido, y dejé a la lógica de negocio buscar el libro por id y armar el HTML de cada vista.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, les separaría las vistas en funciones aparte como vistaLista() y vistaDetalle(), y usaría fetch real a /api/libros en vez de datos locales.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno, la primera corrida ya salió en verde.

- ¿Qué aprendiste al corregirlo?
Aprendí que el hash no viaja al servidor, el navegador lo entrega a JavaScript, y que al cambiar el hash no se recarga el documento, solo se reemplaza el contenido de #app.

- ¿Qué harías distinto la próxima vez?
La próxima vez voy a revisar que mi router.js tenga todas las palabras que pide la verificación: hashchange, location.hash, #/libros, renderRoute, fetch y app, antes de correrla.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion36/sesion36_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion36.html

---
**Firma digital:** MariaLA19
