from fastapi import FastAPI
from booking_app.api import users, country, city, bonus, hotel, hotel_image, room, review, booking, auth
import uvicorn
from booking_app.admin.setup import setup_admin


booking_app = FastAPI(title='Store Project')
booking_app.include_router(users.user_router)
booking_app.include_router(country.country_router)
booking_app.include_router(city.city_router)
booking_app.include_router(bonus.bonus_router)
booking_app.include_router(hotel.hotel_router)
booking_app.include_router(hotel_image.hotel_image_router)
booking_app.include_router(room.room_router)
booking_app.include_router(review.review_router)
booking_app.include_router(booking.booking_router)
booking_app.include_router(auth.auth_router)
setup_admin(booking_app)

if __name__ == '__main__':
    uvicorn.run(booking_app, host='127.0.0.1', port=8001)