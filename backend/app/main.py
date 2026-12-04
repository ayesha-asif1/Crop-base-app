
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from app.database.connection import engine
from app.database.connection import engine, Base
from app import models
from app.routes.farms import router as farm_router
Base.metadata.create_all(bind=engine)
# Initialize FastAPI application
app = FastAPI(
    title="Zarai Dost API",
    description="Agricultural Assistance Platform for Farmers in Punjab, Pakistan",
    version="1.0.0"
)
app.include_router(farm_router)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict origins before production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Zarai Dost API",
        "status": "Running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Zarai Dost"
    }
@app.get("/database-check")
def database_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "success",
            "message": "PostgreSQL connected successfully!"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
