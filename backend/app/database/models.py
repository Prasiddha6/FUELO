from sqlalchemy import Column, Integer, String, Float

from app.database.db import Base


class FuelRequestDB(Base):
    __tablename__ = "fuel_requests"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String)
    vehicle_type = Column(String)
    fuel_type = Column(String)
    quantity = Column(Float)
    latitude = Column(Float)
    longitude = Column(Float)