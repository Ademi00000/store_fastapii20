from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import Hotel
from booking_app.database.schema import HotelInputSchema, HotelOutSchema
from booking_app.database.db import SessionLocal

hotel_router = APIRouter(prefix="/hotel", tags=["Hotel"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@hotel_router.post("/", response_model=HotelOutSchema)
def create_hotel(hotel: HotelInputSchema, db: Session = Depends(get_db)):
    hotel_db = Hotel(**hotel.dict())
    db.add(hotel_db)
    db.commit()
    db.refresh(hotel_db)
    return hotel_db

@hotel_router.get("/", response_model=List[HotelOutSchema])
def list_hotels(db: Session = Depends(get_db)):
    return db.query(Hotel).all()

@hotel_router.get("/{hotel_id}", response_model=HotelOutSchema)
def detail_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(400, "Hotel табылган жок")
    return hotel_db

@hotel_router.put("/{hotel_id}", response_model=HotelOutSchema)
def update_hotel(hotel_id: int, hotel: HotelInputSchema, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(400, "Hotel табылган жок")
    for key, value in hotel.dict().items():
        setattr(hotel_db, key, value)
    db.commit()
    db.refresh(hotel_db)
    return hotel_db

@hotel_router.delete("/{hotel_id}")
def delete_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(400, "Hotel табылган жок")
    db.delete(hotel_db)
    db.commit()
    return {"message": "Hotel өчүрүлдү"}