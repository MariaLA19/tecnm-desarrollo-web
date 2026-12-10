# Bitácora de la Sesión 39 — Monitoreo, Métricas de Salud (/health) y Profiling Web

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)
**Estudiante:** Martha Maria Lopez Alejandro
**Matrícula:** 23531104
**Track:** Python/FastAPI 
**Fecha:**10/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu healthcheck se verá así

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
✅ 01. El servicio sano responde 200
✅ 02. El fallo simulado responde 503
✅ 03. Las métricas están disponibles
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!


## 2. Criterios de aceptación

- [x] El servicio sano responde 200 → HTTP 200
- [x] El fallo simulado responde 503 → HTTP 503
- [x] Las métricas están disponibles → HTTP 200


## 3. Mi contrato C-R-E-O

Contexto: FastAPI en Colab, Python 3.13.18
Rol: API que expone su salud para que un balanceador sepa si está sana
Especificación: GET /health -> 200 {status: ok, db: ok, version: 1.0.0}. GET /health?simular_fallo=true -> 503 {status: error, db: error, version: 1.0.0}. GET /api/metricas -> 200 {uptime, version: 1.0.0}
Output: JSON sin secretos ni rutas internas, solo status, db, version y uptime


### Prompt que utilicé

Ayúdame a implementar en FastAPI un endpoint /health que verifique la base de datos con SELECT 1 y regrese 200 si está sana y 503 si falla, y un endpoint /api/metricas que regrese uptime y version 1.0.0, sin exponer secretos.


## 4. Decisiones de diseño

- Elegí un solo archivo app.py porque el contrato solo pedía 3 rutas.
- Validé en el borde de la API el parámetro simular_fallo como booleano y dejé a la lógica de negocio la función revisar_db() que hace el SELECT 1.
- Si otro equipo consumiera mi API, les documentaría que 200 significa sano y 503 significa sacarlo del tráfico.

Decidí usar SELECT 1 porque es barato, no recorre tablas completas, pero sí comprueba que la dependencia crítica realmente responde.


## 5. Errores, hallazgos y correcciones

- Al principio pensé que con solo regresar un JSON con "error" ya bastaba, pero FastAPI por defecto regresa 200.
- Aprendí que el código HTTP es parte del contrato, no solo el JSON. Por eso usé JSONResponse(status_code=503) para el fallo simulado.
- La próxima vez voy a revisar primero el código de estado que espera el verificador, antes de solo fijarme en el cuerpo de la respuesta.

Lo que más me costó fue el 503, porque no sabía que tenía que forzarlo.


## 6. Evidencia

- **Commit:** https://github.com/MariaLA19/tecnm-desarrollo-web/new/main/auditorias
- **Cuaderno ejecutado:** https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion39/sesion39_laboratorio.
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion39.html

---
**Firma digital:** MariaLA19
