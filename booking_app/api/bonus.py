from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import Bonus
from booking_app.database.schema import BonusInputSchema, BonusOutSchema
from booking_app.database.db import SessionLocal

bonus_router = APIRouter(prefix="/bonus", tags=["Bonus"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@bonus_router.post("/", response_model=BonusOutSchema)
def create_bonus(bonus: BonusInputSchema, db: Session = Depends(get_db)):
    bonus_db = Bonus(**bonus.dict())
    db.add(bonus_db)
    db.commit()
    db.refresh(bonus_db)
    return bonus_db

@bonus_router.get("/", response_model=List[BonusOutSchema])
def list_bonus(db: Session = Depends(get_db)):
    return db.query(Bonus).all()

@bonus_router.get("/{bonus_id}", response_model=BonusOutSchema)
def detail_bonus(bonus_id: int, db: Session = Depends(get_db)):
    bonus_db = db.query(Bonus).filter(Bonus.id == bonus_id).first()
    if not bonus_db:
        raise HTTPException(404, "Bonus табылган жок")
    return bonus_db

@bonus_router.put("/{bonus_id}", response_model=BonusOutSchema)
def update_bonus(bonus_id: int, bonus: BonusInputSchema, db: Session = Depends(get_db)):
    bonus_db = db.query(Bonus).filter(Bonus.id == bonus_id).first()
    if not bonus_db:
        raise HTTPException(404, "Bonus табылган жок")
    for key, value in bonus.dict().items():
        setattr(bonus_db, key, value)
    db.commit()
    db.refresh(bonus_db)
    return bonus_db

@bonus_router.delete("/{bonus_id}")
def delete_bonus(bonus_id: int, db: Session = Depends(get_db)):
    bonus_db = db.query(Bonus).filter(Bonus.id == bonus_id).first()
    if not bonus_db:
        raise HTTPException(404, "Bonus табылган жок")
    db.delete(bonus_db)
    db.commit()
    return {"message": "Bonus өчүрүлдү"}