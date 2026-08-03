from pydantic import BaseModel

class FuelRequest(BaseModel):
    customer_name: str
    vehicle_type: str
    fuel_type: str
    quantity: float
    latitude: float
    longitude: float