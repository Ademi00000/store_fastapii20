from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import Review
from booking_app.database.schema import ReviewInputSchema, ReviewOutSchema
from booking_app.database.db import SessionLocal

review_router = APIRouter(prefix="/review", tags=["Review"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post("/", response_model=ReviewOutSchema)
def create_review(review: ReviewInputSchema, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@review_router.get("/", response_model=List[ReviewOutSchema])
def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()

@review_router.get("/{review_id}", response_model=ReviewOutSchema)
def detail_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise HTTPException(400, "Review табылган жок")
    return review_db

@review_router.put("/{review_id}", response_model=ReviewOutSchema)
def update_review(review_id: int, review: ReviewInputSchema, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise HTTPException(400, "Review табылган жок")
    for key, value in review.dict().items():
        setattr(review_db, key, value)
    db.commit()
    db.refresh(review_db)
    return review_db

@review_router.delete("/{review_id}")
def delete_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise HTTPException(400, "Review табылган жок")
    db.delete(review_db)
    db.commit()
    return {"message": "Review өчүрүлдү"}