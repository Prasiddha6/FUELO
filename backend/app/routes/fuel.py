@router.get("/stations")
def get_stations():
    return [
        {
            "id": 1,
            "name": "Indian Oil",
            "price": 98.45,
            "distance": "1.2 km",
            "rating": "4.8",
            "open": "24 Hours",
            "latitude": 13.0827,
            "longitude": 80.2707,
        },
        {
            "id": 2,
            "name": "HP Petrol Pump",
            "price": 97.90,
            "distance": "2.5 km",
            "rating": "4.6",
            "open": "24 Hours",
            "latitude": 13.0524,
            "longitude": 80.2508,
        },
        {
            "id": 3,
            "name": "Bharat Petroleum",
            "price": 98.10,
            "distance": "3.8 km",
            "rating": "4.7",
            "open": "24 Hours",
            "latitude": 13.1102,
            "longitude": 80.2859,
        },
    ]