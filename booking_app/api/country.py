from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import Country
from booking_app.database.schema import CountryInputSchema, CountryOutSchema
from booking_app.database.db import SessionLocal

country_router = APIRouter(prefix="/country", tags=["Country"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@country_router.post("/", response_model=CountryOutSchema)
def create_country(country: CountryInputSchema, db: Session = Depends(get_db)):
    country_db = Country(**country.dict())
    db.add(country_db)
    db.commit()
    db.refresh(country_db)
    return country_db

@country_router.get("/", response_model=List[CountryOutSchema])
def list_countries(db: Session = Depends(get_db)):
    return db.query(Country).all()

@country_router.get("/{country_id}", response_model=CountryOutSchema)
def detail_country(country_id: int, db: Session = Depends(get_db)):
    country = db.query(Country).filter(Country.id == country_id).first()
    if not country:
        raise HTTPException(400, "Country табылган жок")
    return country

@country_router.put("/{country_id}", response_model=CountryOutSchema)
def update_country(country_id: int, country: CountryInputSchema, db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()
    if not country_db:
        raise HTTPException(400, "Country табылган жок")
    for key, value in country.dict().items():
        setattr(country_db, key, value)
    db.commit()
    db.refresh(country_db)
    return country_db

@country_router.delete("/{country_id}")
def delete_country(country_id: int, db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()
    if not country_db:
        raise HTTPException(400, "Country табылган жок")
    db.delete(country_db)
    db.commit()
    return {"message": "Country өчүрүлдү"}