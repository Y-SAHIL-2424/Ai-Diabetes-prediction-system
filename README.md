# DiaCare AI

Production-ready AI-powered diabetes risk prediction platform built with React, FastAPI, PostgreSQL, and a real scikit-learn/XGBoost ML pipeline.

## Features

- JWT authentication with bcrypt password hashing
- Diabetes prediction using the PIMA Indians Diabetes dataset plus engineered clinical lifestyle features
- Model comparison across Logistic Regression, Random Forest, SVM, and XGBoost
- SHAP explainability for global and per-prediction explanations
- Patient prediction history, analytics dashboard, and recent activity logs
- PDF report generation
- Docker Compose deployment with PostgreSQL, backend, and frontend
- Pytest backend tests and React Testing Library frontend tests

## Architecture

```text
frontend/   React + Vite + Tailwind healthcare SaaS UI
backend/    FastAPI REST API, SQLAlchemy, Alembic, JWT auth
ml/         Training pipeline, model artifacts, metrics, SHAP exports
docker/     Deployment notes and supporting assets
docs/       Setup, API, and deployment documentation
```

## Quick Start

```bash
cp backend/.env.example backend/.env
docker-compose up --build
```

Open:

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs

## Local Development

Backend from the repository root:

```bash
python -m venv .venv
$env:PYTHONPATH="$PWD;$PWD\backend"
.\.venv\Scripts\activate
python -m pip install -r backend/requirements.txt
python -m ml.train
cd backend
alembic upgrade head
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Tests:

```bash
cd ..
$env:SECRET_KEY="test-secret"
$env:DATABASE_URL="sqlite:///./test.db"
$env:PYTHONPATH="$PWD;$PWD\backend"
python -m pytest backend/tests
cd frontend && npm test
```

## Docker

```bash
docker-compose up --build
```

## GitHub

```bash
git init
git add .
git commit -m "Build DiaCare AI diabetes prediction platform"
git branch -M main
git remote add origin https://github.com/<your-user>/<your-repo>.git
git push -u origin main
```

## Environment

Never commit real secrets. Use `backend/.env.example` as the template for production settings.
