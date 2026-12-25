from fastapi import FastAPI

app = FastAPI(
    title="MediFlow API",
    description="Backend API for the MediFlow prescription processing platform.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to MediFlow API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }