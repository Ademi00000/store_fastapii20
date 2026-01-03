from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import City
from booking_app.database.schema import CityInputSchema, CityOutSchema
from booking_app.database.db import SessionLocal

city_router = APIRouter(prefix="/city", tags=["City"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@city_router.post("/", response_model=CityOutSchema)
def create_city(city: CityInputSchema, db: Session = Depends(get_db)):
    city_db = City(**city.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return city_db

@city_router.get("/", response_model=List[CityOutSchema])
def list_cities(db: Session = Depends(get_db)):
    return db.query(City).all()

@city_router.get("/{city_id}", response_model=CityOutSchema)
def detail_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(400, "City табылган жок")
    return city_db

@city_router.put("/{city_id}", response_model=CityOutSchema)
def update_city(city_id: int, city: CityInputSchema, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(400, "City табылган жок")
    for key, value in city.dict().items():
        setattr(city_db, key, value)
    db.commit()
    db.refresh(city_db)
    return city_db

@city_router.delete("/{city_id}")
def delete_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(400, "City табылган жок")
    db.delete(city_db)
    db.commit()
    return {"message": "City өчүрүлдү"}