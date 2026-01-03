from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import RoleChoices, StatusBookChoices
from datetime import date, datetime


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    user_image: Optional[str]
    role: RoleChoices
    created_date: datetime

    model_config = {"from_attributes": True}


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    hash_password: str
    age: Optional[int] = None
    phone_number: Optional[str] = None
    user_image: Optional[str] = None




class UserLoginSchema(BaseModel):
    username: str
    hash_password: str


class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image:str


class CountryInputSchema(BaseModel):
    country_name: str
    country_image:str


class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country_id: int


class CityInputSchema(BaseModel):
    city_name: str
    city_image: str
    country_id: int


class BonusOutSchema(BaseModel):
    id: int
    bonus_image: str
    bonus_name: str

    model_config = {
        "from_attributes": True
    }

class BonusInputSchema(BaseModel):
    bonus_image: str
    bonus_name: str



class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    address: str
    postal_code: int
    city_id: int
    country_id: int
    description: str
    bonus_id: int
    hotel_video: str
    owner_id: int


class HotelInputSchema(BaseModel):
    hotel_name: str
    address: str
    postal_code: int
    city_id: int
    country_id: int
    description: str
    bonus_id: int
    hotel_video: str
    owner_id: int



class HotelImageOutSchema(BaseModel):
    id: int
    image:str
    hotel_id: int


class HotelImageInputSchema(BaseModel):
    image:str
    hotel_id: int


class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    description_name: str
    room_name: str
    room_image: str
    price: int



class RoomInputSchema(BaseModel):
    room_number: int
    description_name: str
    room_name: str
    room_image: str
    price: int
    hotel_id: int

class ReviewOutSchema(BaseModel):
    id: int
    rating: int
    text: str
    user_id: int
    hotel_id: int
    room_id: int


class ReviewInputSchema(BaseModel):
    rating: int
    text: str
    user_id: int
    hotel_id: int
    room_id: int


class BookingOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_id: int
    user_id: int
    status_book: StatusBookChoices
    check_in: date
    check_out: date



class BookingInputSchema(BaseModel):
    hotel_id: int
    room_id: int
    user_id: int