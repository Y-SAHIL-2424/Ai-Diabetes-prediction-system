# Docker Notes

`docker-compose.yml` starts PostgreSQL, trains the ML model artifacts in the backend container if needed, applies Alembic migrations, starts FastAPI, and serves the Vite build through Nginx.

```bash
docker-compose up --build
```

Services:

- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- Swagger: http://localhost:8000/docs

