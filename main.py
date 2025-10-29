from fastapi import FastAPI
from app.database.db import engine, Base
from app.routers import ticket_router
from app.models import ticket

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ticketing Platform API")

# Include routers
app.include_router(ticket_router.router)

@app.get("/")
def home():
    return {"message": "Welcome to the Ticketing API!"}
