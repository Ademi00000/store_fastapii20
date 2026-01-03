from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import Room
from booking_app.database.schema import RoomInputSchema, RoomOutSchema
from booking_app.database.db import SessionLocal

room_router = APIRouter(prefix="/room", tags=["Room"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@room_router.post("/", response_model=RoomOutSchema)
def create_room(room: RoomInputSchema, db: Session = Depends(get_db)):
    room_db = Room(**room.dict())
    db.add(room_db)
    db.commit()
    db.refresh(room_db)
    return room_db

@room_router.get("/", response_model=List[RoomOutSchema])
def list_rooms(db: Session = Depends(get_db)):
    return db.query(Room).all()

@room_router.get("/{room_id}", response_model=RoomOutSchema)
def detail_room(room_id: int, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(404, "Room табылган жок")
    return room_db

@room_router.put("/{room_id}", response_model=RoomOutSchema)
def update_room(room_id: int, room: RoomInputSchema, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(404, "Room табылган жок")
    for key, value in room.dict().items():
        setattr(room_db, key, value)
    db.commit()
    db.refresh(room_db)
    return room_db

@room_router.delete("/{room_id}")
def delete_room(room_id: int, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(404, "Room табылган жок")
    db.delete(room_db)
    db.commit()
    return {"message": "Room өчүрүлдү"}