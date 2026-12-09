# Bitácora de la Sesión 38 — Tareas en Segundo Plano (Background Tasks) Asíncronas

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu tarea en segundo plano se verá así

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

✅ 01. El reporte se acepta de inmediato
✅ 02. La tarea se consulta por id
✅ 03. Una tarea inexistente es 404

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

VERIFICACIÓN DEL RESULTADO · 1 comprobaciones

✅ El trabajo quedó registrado en el log

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

VERIFICACIÓN DEL RESULTADO · 1 comprobaciones

✅ Se usa BackgroundTasks

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El reporte se acepta de inmediato → HTTP 202
- [x] La tarea se consulta por id → HTTP 200
- [x] Una tarea inexistente es 404 → HTTP 404
- [x] El trabajo quedó registrado en el log
- [x] Se usa BackgroundTasks


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + Google Colab, BackgroundTasks, sin hacer el trabajo pesado antes de responder. |
| **Rol** | Asistente técnico como ingeniero backend que hace reportes en segundo plano para la API de libros. |
| **Especificación** | POST /api/reportes con {"email": "ana@ejemplo.com"} responde 202 con {"tarea_id": "r1", "estado": "en_proceso"} y usa BackgroundTasks. GET /api/reportes/{tarea_id} responde 200 con estado completado. GET /api/reportes/no-existe responde 404. El trabajo escribe el email en reportes.log. |
| **Output** | Un archivo completo, listo para pegar en celda %%writefile de Colab: app.py. |


### Prompt que utilicé

Ayúdame a completar la Sesión 38. Dame app.py completo, donde POST /api/reportes responda 202 con tarea_id y estado en_proceso y use BackgroundTasks para escribir el email en reportes.log, GET /api/reportes/{tarea_id} responda 200 con estado completado y una tarea inexistente responda 404.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí un diccionario tareas en memoria con tarea_id como llave y el estado como valor, porque así puedo consultar la tarea por id sin base de datos.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé que la tarea existiera para dar 404 si no existe, y dejé a la lógica de negocio escribir el email en reportes.log en segundo plano.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, les guardaría las tareas en base de datos en vez de en memoria, para que no se pierdan si se reinicia el servidor, y les agregaría un endpoint para listar todas las tareas.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno, la primera corrida ya salió en verde.

- ¿Qué aprendiste al corregirlo?
Aprendí que BackgroundTasks se inyecta como parámetro y se ejecuta después de la respuesta, por eso el cliente recibe 202 antes de que termine el trabajo, y el log demuestra que sí se ejecutó.

- ¿Qué harías distinto la próxima vez?
La próxima vez voy a revisar que mi app.py tenga BackgroundTasks y que el GET de una tarea que sí existe devuelva completado, antes de correr la verificación.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion38/sesion38_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion38.html

---
**Firma digital:** MariaLA19
