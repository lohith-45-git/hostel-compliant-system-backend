from pydantic import BaseModel

class RoomCreate(BaseModel):
    number: int
    capacity: int