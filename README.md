# ParkEasy

A vehicle parking app. Admins manage parking lots, users book and release spots and pay by the hour.

## Tech stack
- Frontend: React (Vite), React Router, Axios, Chart.js, plain CSS and CSS modules
- Backend: FastAPI, Pydantic, SQLAlchemy, PostgreSQL
- Redis for caching, Celery for background jobs (reminders, monthly report, CSV export)
- Login with JWT and bcrypt, separate admin and user roles

## How to run
1. Start PostgreSQL and Redis (from the project root):

       docker compose up -d

   Without Docker, install PostgreSQL and Redis, then in psql run:

       CREATE USER parkeasy WITH PASSWORD 'parkeasy';
       CREATE DATABASE parkeasy OWNER parkeasy;

2. Backend (inside the backend folder):

       python -m venv .venv
       source .venv/bin/activate
       pip install -r requirements.txt
       cp .env.example .env
       uvicorn app.main:app --reload

3. Celery (two more terminals, inside the backend folder):

       celery -A app.celery_app:celery_app worker -l info
       celery -A app.celery_app:celery_app beat -l info

4. Frontend (inside the frontend folder):

       npm install
       npm run dev

Open http://localhost:5173 and log in as admin / admin123.

## Folders
- backend/app: the FastAPI app (models, schemas, routers, tasks)
- frontend/src: the React app (pages, components, context)
