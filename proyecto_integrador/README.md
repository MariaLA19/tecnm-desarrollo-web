# Proyecto Integrador - Tablero -> Tarea API
Curso: Desarrollo de Aplicaciones Web (DAB-2201)
Autora: Martha Maria Lopez Alejandro
Dominio: Tablero (1) -> Tarea (N)
## Instalacion local
cd proyecto_integrador
pip install -r requirements.txt
copy .env.example .env
uvicorn src.main:app --reload --port 8001
API en http://127.0.0.1:8001 - SPA en / - Docs en /docs - Health en /health
## Variables
DATABASE_URL, SECRET_KEY, ENTORNO=dev, PORT=8000, ALLOWED_ORIGINS
## Migracion
alembic upgrade head
## Pruebas
pytest -v
## Docker
docker build -t proyecto .
docker run --rm -p 8000:8000 --env-file .env proyecto
## Tag
v1.0-final
