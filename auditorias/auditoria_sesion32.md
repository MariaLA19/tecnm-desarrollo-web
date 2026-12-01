# Bitácora de la Sesión 32 — Despliegue en la Nube (Render / Codespaces) y Env Vars

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 01/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu configuración se verá así

VERIFICACIÓN DEL RESULTADO · 1 casos · app.py

✅ 01. La configuración no secreta se expone

RESULTADO: 1/1 casos correctos. ¡Resultado logrado!


VERIFICACIÓN DEL RESULTADO · 1 comprobaciones

✅ La configuración obligatoria falla rápido

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


VERIFICACIÓN DEL RESULTADO · 2 comprobaciones

✅ Variables documentadas
✅ .env fuera del repositorio

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!



## 2. Criterios de aceptación

- [x] La configuración no secreta se expone → HTTP 200
- [x] La configuración obligatoria falla rápido
- [x] Variables documentadas
- [x] .env fuera del repositorio



## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | FastAPI + Google Colab, configuración por variables de entorno, sin secretos en el código ni en la respuesta. |
| **Rol** | Asistente técnico como ingeniero backend que centraliza la configuración de la API de libros y la hace segura para despliegue en la nube. |
| **Especificación** | config.py con cargar_config() que lee DATABASE_URL y SECRET_KEY como obligatorias y lanza RuntimeError si falta una. ENTORNO por defecto dev y DEBUG por defecto false. GET /api/config devuelve solo {"entorno": "dev", "debug": false}, nunca SECRET_KEY ni DATABASE_URL. .env.example documenta DATABASE_URL, SECRET_KEY, ENTORNO y DEBUG sin valores reales. .gitignore excluye .env. |
| **Output** | Cuatro archivos completos, listos para pegar en celdas %%writefile de Colab: config.py, .env.example, .gitignore y app.py. |


### Prompt que utilicé

Ayúdame a completar la Sesión 32. Dame config.py, .env.example, .gitignore y app.py completos, donde config.py lea DATABASE_URL y SECRET_KEY como obligatorias y falle con RuntimeError si falta una, ENTORNO por defecto dev y DEBUG por defecto false, y GET /api/config devuelva solo entorno y debug, sin exponer secretos.



## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí un módulo central config.py con una sola función cargar_config() que se lee una vez al arrancar, porque así no hay os.getenv regado por todo el código y hay un único contrato de configuración.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé que faltara una variable obligatoria para fallar rápido, y que /api/config nunca devolviera secretos. A la lógica de negocio dejé que app.py solo usara la configuración ya validada.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, usaría pydantic-settings para validar tipos, documentaría en el README cómo configurar las variables en Render, y agregaría un endpoint /health que no dependa de los secretos.



## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno, la primera corrida ya salió en verde.

- ¿Qué aprendiste al corregirlo?
Aprendí que fallar rápido al arrancar es mejor que fallar en producción, porque si falta SECRET_KEY el servidor no debe arrancar y el error se ve de inmediato.

- ¿Qué harías distinto la próxima vez?
La próxima vez revisaría primero que /api/config no filtre secretos por accidente, porque un solo campo de más en la respuesta puede exponer la clave.



## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion32/sesion32_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion32.html

---
**Firma digital:** MariaLA19
