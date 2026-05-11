from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.room import Room
from schemas.room import RoomCreate

router = APIRouter()

@router.post("/rooms")
def create_room(room: RoomCreate, db: Session = Depends(get_db)):
    new_room = Room(number=room.number, capacity=room.capacity)
    db.add(new_room)
    db.commit()
    return {"msg": "Room created"}

@router.get("/rooms")
def get_rooms(db: Session = Depends(get_db)):
    return db.query(Room).all()

# ✅ DELETE ROOM
@router.delete("/rooms/{id}")
def delete_room(id: int, db: Session = Depends(get_db)):
    room = db.query(Room).get(id)
    if room:
        db.delete(room)
        db.commit()
    return {"msg": "Room deleted"}