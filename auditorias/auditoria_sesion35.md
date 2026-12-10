# Bitácora de la Sesión 35 — Renderizado Dinámico del DOM y Estado del Cliente

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu interfaz reactiva se verá así

VERIFICACIÓN DEL RESULTADO · 2 comprobaciones

✅ Hay estado, render y eventos
✅ La página carga el renderizador

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] Hay estado, render y eventos
- [x] La página carga el renderizador


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | JavaScript + HTML, DOM y estado del cliente, en Google Colab, sin recargar la página. |
| **Rol** | Asistente técnico como ingeniera frontend que hace una lista reactiva con estado y render. |
| **Especificación** | app.js con const estado con libros, function render() que reconstruye la lista con innerHTML y createElement, botón Eliminar que actualiza el estado y vuelve a renderizar, con addEventListener y querySelector. index.html con ul id="lista" y script src="app.js". |
| **Output** | Dos archivos completos, listos para pegar en celdas %%writefile de Colab: index.html y app.js. |


### Prompt que utilicé

Ayúdame a completar la Sesión 35. Dame index.html y app.js completos, donde app.js tenga un estado con libros, una función render que reconstruya la lista, un botón Eliminar que actualice el estado y vuelva a renderizar, usando innerHTML, createElement, addEventListener y querySelector.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí un objeto estado con los libros como fuente de verdad y una función render() que reconstruye toda la lista, porque así el DOM siempre es consecuencia del estado y no se miente.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé el clic del botón Eliminar con su data-id, y dejé a la lógica de negocio filtrar el libro del estado y volver a llamar a render().

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, les pondría la lista con fetch desde la API en vez de datos fijos, y usaría delegación de eventos en la ul para no poner un listener en cada botón.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno, la primera corrida ya salió en verde.

- ¿Qué aprendiste al corregirlo?
Aprendí que si borro un elemento del DOM a mano pero no del estado, el próximo render lo revive, por eso siempre hay que cambiar primero el estado y dejar que render haga el resto.

- ¿Qué harías distinto la próxima vez?
La próxima vez voy a revisar que mi app.js tenga todas las palabras que pide la verificación: estado, render, innerHTML, addEventListener y querySelector, antes de correrla.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion35/sesion35_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion35.html

---
**Firma digital:** MariaLA19
