# API Documentation

Interactive OpenAPI documentation is available at `/docs` when the backend is running.

## Core Endpoints

- `POST /auth/register` creates a user and returns a JWT.
- `POST /auth/login` authenticates a user and returns a JWT.
- `GET /auth/me` returns the current authenticated user.
- `POST /predict` validates clinical inputs, runs the trained ML pipeline, stores the prediction, and returns risk and explanation.
- `GET /history` returns authenticated user prediction history.
- `GET /dashboard` returns analytics, trends, recent activity, and model metrics.
- `GET /reports/download/{prediction_id}` returns a PDF report.

Authenticated endpoints require:

```http
Authorization: Bearer <token>
```

