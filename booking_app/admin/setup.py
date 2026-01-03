from .views import UserProfileAdmin, CountryAdmin, CityAdmin, BonusAdmin, HotelAdmin, HotelImageAdmin, RoomAdmin, ReviewAdmin, BookingAdmin
from fastapi import FastAPI
from sqladmin import Admin
from booking_app.database.db import engine


def setup_admin(booking_app: FastAPI):
      admin = Admin(booking_app, engine)
      admin.add_view(UserProfileAdmin)
      admin.add_view(CountryAdmin)
      admin.add_view(CityAdmin)
      admin.add_view(BonusAdmin)
      admin.add_view(HotelAdmin)
      admin.add_view(HotelImageAdmin)
      admin.add_view(RoomAdmin)
      admin.add_view(ReviewAdmin)
      admin.add_view(BookingAdmin)