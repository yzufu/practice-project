from fastapi import FastAPI
from app.routes import router
from app.database import engine, Base
import os

# Создание таблиц
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Practice Project API",
    description="API для управления заметками и анализа логов",
    version="1.0.0"
)

# CORS middleware
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Practice Project API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": "2024-01-01T00:00:00Z"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)