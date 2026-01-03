from .db import Base
from sqlalchemy import Integer, String, Enum, ForeignKey, Date, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime
from passlib.hash import bcrypt

class RoleChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'


class StatusChoicesRoom(str, PyEnum):
    simple = 'simple'
    lux = 'lux'
    vip = 'vip'
    president = 'president'


class StatusChoicesFree(str, PyEnum):
    free = 'free'
    unavailable = 'unavailable'


class StatusBookChoices(str, PyEnum):
    cancelled = 'cancelled'
    confirmed = 'confirmed'

class UserProfile(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    username: Mapped[str] = mapped_column(String(30), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String)
    user_image: Mapped[Optional[str]] = mapped_column(String)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    hash_password: Mapped[str] = mapped_column(String, nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.today)
    user: Mapped[List['Hotel']] = relationship('Hotel', back_populates='owner',
                                               cascade='all, delete-orphan')
    user_review: Mapped[List['Review']] = relationship(
        'Review', back_populates='user'
    )
    bookings: Mapped[List['Booking']] = relationship(
        'Booking', back_populates='user'
    )
    user_token: Mapped[List['RefreshToken']] = relationship('RefreshToken',
                                                            back_populates='token_user',
                                                            cascade='all, delete-orphan'
                                                            )

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id', ondelete='CASCADE'), nullable=False)
    token_user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='user_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_name: Mapped[str] = mapped_column(String(100), unique=True)
    country_image: Mapped[str] = mapped_column(String)
    city: Mapped[List['City']] = relationship('City',back_populates='country')
    hotels: Mapped[List['Hotel']] = relationship(
        'Hotel', back_populates='country',
        cascade='all, delete-orphan'
    )

    def str(self):
        return f'{self.country_name}'


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(100), unique=True)
    city_image: Mapped[str] = mapped_column(String)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    country: Mapped["Country"] = relationship("Country",back_populates="city")
    hotels: Mapped[List['Hotel']] = relationship(
        'Hotel', back_populates='city',
        cascade='all, delete-orphan'
    )

class Bonus(Base):
    __tablename__ = 'bonus'


    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    bonus_image: Mapped[str] = mapped_column(String)
    bonus_name: Mapped[str] = mapped_column(String(100), unique=True)
    hotels: Mapped[List['Hotel']] = relationship(
        'Hotel', back_populates='bonus'
    )


class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(100))
    address: Mapped[str] = mapped_column(String(50))
    postal_code: Mapped[int] = mapped_column(Integer)

    city_id: Mapped[str] = mapped_column(ForeignKey('city.id'))
    city: Mapped[City] = relationship('City', back_populates='hotels')
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    country: Mapped[Country] = relationship(
        'Country', back_populates='hotels')



    description: Mapped[str] = mapped_column(Text)
    bonus_id: Mapped[int] = mapped_column(ForeignKey('bonus.id'))
    bonus: Mapped[Bonus] = relationship('Bonus', back_populates='hotels')
    hotel_video: Mapped[str] = mapped_column(String)
    owner_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    owner: Mapped[UserProfile] = relationship(
        'UserProfile', back_populates='user')
    hotel_images: Mapped[List['HotelImage']] = relationship(
        'HotelImage', back_populates='hotel', cascade='all, delete-orphan'
    )
    rooms: Mapped[List['Room']] = relationship(
        'Room', back_populates='hotel', cascade='all, delete-orphan'
    )
    reviews: Mapped[List['Review']] = relationship(
        'Review', back_populates='hotel'
    )
    bookings: Mapped[List['Booking']] = relationship(
        'Booking', back_populates='hotel'
    )


class HotelImage(Base):
    __tablename__ = 'hotel_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    image: Mapped[str] = mapped_column(String)


    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_images')


class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(Hotel, back_populates='rooms')

    room_number: Mapped[int] = mapped_column(Integer)
    description_name: Mapped[str] = mapped_column(Text)
    room_name: Mapped[str] = mapped_column(String(50))
    room_image: Mapped[str] = mapped_column(String)
    status: Mapped[StatusChoicesRoom] = mapped_column(String,Enum(StatusChoicesRoom), default=StatusChoicesRoom.simple)
    price: Mapped[int] = mapped_column(Integer)
    room_review: Mapped[List['Review']] = relationship(
        'Review', back_populates='room'
    )

    bookings: Mapped[List['Booking']] = relationship(
        'Booking', back_populates='room'
    )

class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    rating: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)


    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_review')
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(Hotel, back_populates='reviews')
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room: Mapped[Room] = relationship(Room, back_populates='room_review')


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    status_book: Mapped[StatusBookChoices] = mapped_column(Enum(StatusBookChoices), nullable=False,


default=StatusBookChoices.confirmed)
    check_in: Mapped[date] = mapped_column(Date, default=date.today)
    check_out: Mapped[date] = mapped_column(Date, default=date.today)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))

    hotel: Mapped[Hotel] = relationship(Hotel, back_populates='bookings')
    room: Mapped[Room] = relationship(Room, back_populates='bookings')
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='bookings')