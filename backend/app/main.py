from fastapi import FastAPI
from backend.app.config import APP_NAME, DEBUG

app = FastAPI(
    title=APP_NAME,
    description="Backend API for the MediFlow prescription processing platform.",
    version="1.0.0",
    debug=DEBUG
)


@app.get("/")
def home():
    return {
        "message": "Welcome to MediFlow API",
        "status": "running",
        "environment": "development"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }