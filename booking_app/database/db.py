target_metadata = None
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import create_engine
from sqlalchemy.orm import declarative_base

DB_URL = 'postgresql://postgres:admin@localhost/FastAPIBooking_app'
engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()



