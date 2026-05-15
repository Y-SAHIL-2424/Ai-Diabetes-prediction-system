# Setup Guide

## Backend

```powershell
python -m venv .venv
$env:PYTHONPATH="$PWD;$PWD\backend"
.\.venv\Scripts\activate
python -m pip install -r backend/requirements.txt
python -m ml.train
cd backend
copy .env.example .env
alembic upgrade head
uvicorn app.main:app --reload
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

## Database

The production configuration expects PostgreSQL. Docker Compose starts PostgreSQL automatically.
