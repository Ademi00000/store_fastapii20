from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from booking_app.database.models import UserProfile
from booking_app.database.schema import UserProfileInputSchema, UserProfileOutSchema, UserLoginSchema
from booking_app.database.db import SessionLocal

user_router = APIRouter(prefix="/user", tags=["UserProfile"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user_router.post("/", response_model=UserProfileOutSchema)
def create_user(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict(exclude={"password"}))
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@user_router.get("/", response_model=List[UserProfileOutSchema])
def list_users(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()

@user_router.get("/{user_id}", response_model=UserProfileOutSchema)
def detail_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user:
        raise HTTPException(400, "User табылган жок")
    return user

@user_router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user:
        raise HTTPException(400, "User табылган жок")
    db.delete(user)
    db.commit()
    return {"message": "User өчүрүлдү"}

@user_router.post("/login", response_model=UserProfileOutSchema)
def login(data: UserLoginSchema, db: Session = Depends(get_db)):
    user = db.query(UserProfile).filter(UserProfile.username == data.username).first()
    if not user or not (data.password, user.hash_password):
        raise HTTPException(400, "Туура эмес маалымат")
    return user
