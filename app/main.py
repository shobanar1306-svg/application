# app/main.py
from fastapi import FastAPI
from app.routers import health
from app.config.database import Base, engine

# Create DB tables (for SQLite demo)
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(health.router)

@app.get("/")
def root():
    return {"message": "Server running successfully!"}
