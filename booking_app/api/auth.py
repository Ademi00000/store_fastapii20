from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
from jose import jwt
from typing import Optional

from booking_app.database.db import SessionLocal
from booking_app.database.models import UserProfile, RefreshToken
from booking_app.database.schema import (
    UserProfileInputSchema,
    UserLoginSchema
)
from booking_app.config import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_LIFETIME,
    REFRESH_TOKEN_LIFETIME
)



auth_router = APIRouter(prefix='/auth', tags=['Auth'])

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login')



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)




def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta
        if expires_delta
        else timedelta(minutes=ACCESS_TOKEN_LIFETIME)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(data: dict):
    return create_access_token(
        data,
        expires_delta=timedelta(days=REFRESH_TOKEN_LIFETIME)
    )



@auth_router.post('/register/', response_model=dict)
async def register(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    if db.query(UserProfile).filter(UserProfile.username == user.username).first():
        raise HTTPException(status_code=400, detail='Мындай username бар')

    if db.query(UserProfile).filter(UserProfile.email == user.email).first():
        raise HTTPException(status_code=400, detail='Мындай email бар')

    user_db = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        age=user.age,
        phone_number=user.phone_number,
        user_image=user.user_image,
        hash_password=get_password_hash(user.password)
    )

    db.add(user_db)
    db.commit()
    db.refresh(user_db)

    return {'message': 'Сиз регистрация болдунуз'}



@auth_router.post('/login/', response_model=dict)
async def login(user: UserLoginSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(
        UserProfile.username == user.username
    ).first()

    if not user_db or not verify_password(user.password, user_db.hash_password):
        raise HTTPException(
            status_code=401,
            detail='Сиз жазган маалымат туура эмес'
        )

    access_token = create_access_token({'sub': user_db.username})
    refresh_token = create_refresh_token({'sub': user_db.username})

    token_db = RefreshToken(
        user_id=user_db.id,
        token=refresh_token
    )
    db.add(token_db)
    db.commit()

    return {
        'access_token': access_token,
        'refresh_token': refresh_token,
        'token_type': 'Bearer'
    }


@auth_router.post('/logout/')
async def logout(refresh_token: str, db: Session = Depends(get_db)):
    stored_token = db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()

    if not stored_token:
        raise HTTPException(status_code=401, detail='Маалымат туура эмес')


    db.delete(stored_token)
    db.commit()

    return {'message': 'Вышли'}


@auth_router.post('/refresh')
async def refresh(refresh_token: str, db: Session = Depends(get_db)):
    stored_token = db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()
    if not stored_token:
        raise HTTPException(status_code=401, detail="Маалымат туура эмес")

    access_token = create_access_token({'sub': stored_token.id})

    return { 'access_tok en': access_token, 'token_type': 'Bearer'}