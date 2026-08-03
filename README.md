# Fuelo

Fuelo is a full-stack fuel delivery platform that helps users request fuel in emergencies, especially in rural and remote areas.

## Features

- User authentication
- Emergency fuel requests
- Nearby fuel stations
- Delivery partner support
- Live request tracking
- FastAPI backend
- React + Vite frontend

## Tech Stack

Frontend
- React
- Vite
- Axios

Backend
- FastAPI
- SQLAlchemy
- SQLite

## Folder Structure

```
Fuelo
├── backend
├── frontend
```

## Backend

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

## API

```
http://127.0.0.1:8000/docs
```
