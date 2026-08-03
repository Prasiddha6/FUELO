from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes.fuel import router as fuel_router
from app.database.db import Base, engine
from app.database import models

app = FastAPI(
    title="Fuelo API",
    version="1.0.0",
    description="Backend API for the Fuelo platform"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register API routes
app.include_router(fuel_router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {
        "application": "Fuelo",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
