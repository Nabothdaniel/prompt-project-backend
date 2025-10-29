from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.db import SessionLocal
from app import models, schemas

router = APIRouter(prefix="/tickets", tags=["Tickets"])

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.ticket_schema.Ticket)
def create_ticket(ticket: schemas.ticket_schema.TicketCreate, db: Session = Depends(get_db)):
    new_ticket = models.ticket.Ticket(**ticket.dict())
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket

@router.get("/", response_model=list[schemas.ticket_schema.Ticket])
def get_tickets(db: Session = Depends(get_db)):
    return db.query(models.ticket.Ticket).all()
