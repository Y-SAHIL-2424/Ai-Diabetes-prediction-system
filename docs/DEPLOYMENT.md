# Deployment Guide

## Docker Compose

```bash
cp backend/.env.example backend/.env
docker-compose up --build
```

## Render or Railway

Deploy PostgreSQL first, set `DATABASE_URL`, then deploy the backend from `backend/Dockerfile`. The backend container trains the model artifacts during startup if they are absent. Deploy the frontend as a static Vite app with `VITE_API_URL` pointing at the backend URL.

## Vercel

Use Vercel for `frontend/` only:

```bash
cd frontend
npm install
npm run build
```

Set `VITE_API_URL=https://your-backend.example.com`.

## AWS EC2

Install Docker and Docker Compose, copy the repository, configure `backend/.env`, then run:

```bash
docker-compose up -d --build
```

