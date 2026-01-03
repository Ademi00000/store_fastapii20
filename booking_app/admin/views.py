from booking_app.database.models import UserProfile, Country, City, Bonus, Hotel, HotelImage, Room, Review, Booking
from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class CountryAdmin(ModelView, model=Country):
    column_list = [Country.id, Country.country_name]


class CityAdmin(ModelView, model=City):
    column_list = [City.id, City.city_name]


class BonusAdmin(ModelView, model=Bonus):
    column_list = [Bonus.id, Bonus.bonus_name]


class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.id, Hotel.hotel_name]


class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.id]


class RoomAdmin(ModelView, model=Room):
    column_list = [Room.id, Room.room_name]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id]


class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.id]