# Bitácora de la Sesión 37 — Pruebas Automatizadas E2E con Postman / Newman CLI

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (ijmarquezl)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu suite E2E se verá así

VERIFICACIÓN DEL RESULTADO · 2 comprobaciones

✅ La colección tiene aserciones y variables
✅ El entorno define la URL base

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

VERIFICACIÓN DEL RESULTADO · 1 comprobaciones

✅ La colección tiene al menos cinco peticiones

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] La colección tiene aserciones y variables
- [x] El entorno define la URL base
- [x] La colección tiene al menos cinco peticiones


## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Postman / Newman, colección E2E v2.1, en Google Colab, flujo registro -> login -> crear -> listar -> perfil. |
| **Rol** | Asistente técnico como ingeniera QA que hace pruebas E2E de la API de libros con Postman. |
| **Especificación** | coleccion.json con info.schema v2.1 y 5 peticiones en orden: registro, login, crear libro, listar libros y perfil. Login guarda el token con pm.environment.set. Peticiones protegidas usan Bearer {{token}}. Cada petición con pm.response.to.have.status y validación del JSON. entorno.json con values y base_url http://127.0.0.1:8000. |
| **Output** | Dos archivos completos, listos para pegar en celdas %%writefile de Colab: coleccion.json y entorno.json. |


### Prompt que utilicé

Ayúdame a completar la Sesión 37. Dame coleccion.json y entorno.json completos, donde coleccion.json sea v2.1 con 5 peticiones en orden registro, login, crear libro, listar libros y perfil, el login guarde el token con pm.environment.set, las protegidas usen {{token}} y cada una tenga pm.response.to.have.status, y entorno.json tenga base_url.


## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
Elegí el orden registro -> login -> crear libro -> listar libros -> perfil, porque en Postman el orden de los elementos es el orden de ejecución y así el token ya está guardado cuando lo necesitan las demás.

- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
En el borde validé en cada petición el código HTTP con pm.response.to.have.status y que el JSON tuviera la propiedad esperada, y dejé a la lógica de negocio lo de guardar el token en el login.

- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
Si mañana otro equipo consumiera mi API, les agregaría variables para el email y password, y les dejaría un README con el comando newman run coleccion.json -e entorno.json para que corran toda la suite.


## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
Ninguno, la primera corrida ya salió en verde.

- ¿Qué aprendiste al corregirlo?
Aprendí que una prueba E2E no solo mira el código HTTP, también valida el contenido del JSON, y que la variable {{token}} se guarda en el login y se usa en perfil.

- ¿Qué harías distinto la próxima vez?
La próxima vez voy a revisar que mi colección tenga las 3 palabras que pide la verificación: pm.response.to.have.status, pm.environment.set y {{token}}, antes de correrla.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion37/sesion37_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion37.html

---
**Firma digital:** MariaLA19
