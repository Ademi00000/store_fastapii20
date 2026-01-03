from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import Booking
from booking_app.database.schema import BookingInputSchema, BookingOutSchema
from booking_app.database.db import SessionLocal

booking_router = APIRouter(prefix="/booking", tags=["Booking"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@booking_router.post("/", response_model=BookingOutSchema)
def create_booking(booking: BookingInputSchema, db: Session = Depends(get_db)):
    booking_db = Booking(**booking.dict())
    db.add(booking_db)
    db.commit()
    db.refresh(booking_db)
    return booking_db

@booking_router.get("/", response_model=List[BookingOutSchema])
def list_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).all()

@booking_router.get("/{booking_id}", response_model=BookingOutSchema)
def detail_booking(booking_id: int, db: Session = Depends(get_db)):
    booking_db = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking_db:
        raise HTTPException(400, "Booking табылган жок")
    return booking_db

@booking_router.put("/{booking_id}", response_model=BookingOutSchema)
def update_booking(booking_id: int, booking: BookingInputSchema, db: Session = Depends(get_db)):
    booking_db = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking_db:
        raise HTTPException(400, "Booking табылган жок")
    for key, value in booking.dict().items():
        setattr(booking_db, key, value)
    db.commit()
    db.refresh(booking_db)
    return booking_db

@booking_router.delete("/{booking_id}")
def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    booking_db = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking_db:
        raise HTTPException(400, "Booking табылган жок")
    db.delete(booking_db)
    db.commit()
    return {"message": "Booking өчүрүлдү"}