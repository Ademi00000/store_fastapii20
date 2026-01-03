from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import HotelImage
from booking_app.database.schema import HotelImageInputSchema, HotelImageOutSchema
from booking_app.database.db import SessionLocal

hotel_image_router = APIRouter(prefix="/hotel_image", tags=["HotelImage"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@hotel_image_router.post("/", response_model=HotelImageOutSchema)
def create_hotel_image(hotel_image: HotelImageInputSchema, db: Session = Depends(get_db)):
    hotel_image_db = HotelImage(**hotel_image.dict())
    db.add(hotel_image_db)
    db.commit()
    db.refresh(hotel_image_db)
    return hotel_image_db

@hotel_image_router.get("/", response_model=List[HotelImageOutSchema])
def list_hotel_images(db: Session = Depends(get_db)):
    return db.query(HotelImage).all()

@hotel_image_router.get("/{image_id}", response_model=HotelImageOutSchema)
def detail_hotel_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(HotelImage).filter(HotelImage.id == image_id).first()
    if not image_db:
        raise HTTPException(400, "HotelImage табылган жок")
    return image_db

@hotel_image_router.put("/{image_id}", response_model=HotelImageOutSchema)
def update_hotel_image(image_id: int, hotel_image: HotelImageInputSchema, db: Session = Depends(get_db)):
    image_db = db.query(HotelImage).filter(HotelImage.id == image_id).first()
    if not image_db:
        raise HTTPException(400, "HotelImage табылган жок")
    for key, value in hotel_image.dict().items():
        setattr(image_db, key, value)
    db.commit()
    db.refresh(image_db)
    return image_db

@hotel_image_router.delete("/{image_id}")
def delete_hotel_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(HotelImage).filter(HotelImage.id == image_id).first()
    if not image_db:
        raise HTTPException(400, "HotelImage табылган жок")
    db.delete(image_db)
    db.commit()
    return {"message": "HotelImage өчүрүлдү"}