from sqlalchemy import Column, Integer, String, Float
from app.database.db import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    event_name = Column(String, index=True)
    price = Column(Float)
    category = Column(String)
    available = Column(Integer)
    sold = Column(Integer, default=0)
