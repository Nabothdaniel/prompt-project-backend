from pydantic import BaseModel

class TicketBase(BaseModel):
    event_name: str
    price: float
    category: str
    available: int

class TicketCreate(TicketBase):
    pass

class Ticket(TicketBase):
    id: int

    class Config:
        orm_mode = True
