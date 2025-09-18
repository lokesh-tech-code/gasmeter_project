# Gas Meter System - Minimal Django REST Starter

This is a minimal starter project for the **Sistema de Medição de Gás** technical test.
It includes models, serializers, simple viewsets, and Docker Compose configuration with Postgres.

## What is included
- Django project `gasmeter`
- App `core` with models: Condominio, Torre, Apartamento, Pessoa, Hidrometro, Leitura
- DRF viewsets and routers for CRUD
- Swagger/OpenAPI with drf-spectacular
- `docker-compose.yml` and `Dockerfile` for the backend
- `.env.example` with environment variables
- `requirements.txt`

## Quick run (with Docker)
1. Copy `.env.example` to `.env` and edit if needed.
2. Build and run:
   ```bash
   docker-compose up --build
   ```
3. Apply migrations (inside container) and create superuser if needed:
   ```bash
   docker-compose exec web python manage.py migrate
   docker-compose exec web python manage.py createsuperuser
   ```
4. Access API at `http://localhost:8000/api/` and Swagger at `/api/schema/swagger-ui/`

## If running locally without Docker
- Create a virtual environment, install `-r requirements.txt`, set DATABASE_URL or use default sqlite
- Run `python manage.py migrate` and `python manage.py runserver`

## Notes
This is a starter template — feel free to extend validations, permissions, pagination and tests.
