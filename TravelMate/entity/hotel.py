
from entity.bookable import Bookable


class Hotel(Bookable):

    def __init__(
        self,
        hotel_id=None,
        hotel_name="",
        city="",
        rooms_available=0,
        price_per_night=0.0
    ):
        self.hotel_id = hotel_id
        self.hotel_name = hotel_name
        self.city = city
        self.rooms_available = rooms_available
        self.price_per_night = price_per_night

    @property
    def hotel_id(self):
        return self._hotel_id

    @hotel_id.setter
    def hotel_id(self, value):
        self._hotel_id = value

    @property
    def hotel_name(self):
        return self._hotel_name

    @hotel_name.setter
    def hotel_name(self, value):
        self._hotel_name = value

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        self._city = value

    @property
    def rooms_available(self):
        return self._rooms_available

    @rooms_available.setter
    def rooms_available(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Available rooms cannot be negative")
        self._rooms_available = value

    @property
    def price_per_night(self):
        return self._price_per_night

    @price_per_night.setter
    def price_per_night(self, value):
        if value < 0:
            raise ValueError("Price per night cannot be negative")
        self._price_per_night = float(value)

    def check_availability(self, quantity: int) -> bool:
        if quantity <= 0:
            raise ValueError("Room quantity must be greater than zero")

        return self.rooms_available >= quantity

    def reserve(self, quantity: int) -> None:
        if not self.check_availability(quantity):
            raise ValueError("Not enough rooms available")

        self.rooms_available -= quantity

    def release(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Room quantity must be greater than zero")

        self.rooms_available += quantity

    def __str__(self):
        return (
            f"Hotel ID: {self.hotel_id}\n"
            f"Hotel Name: {self.hotel_name}\n"
            f"City: {self.city}\n"
            f"Rooms Available: {self.rooms_available}\n"
            f"Price Per Night: {self.price_per_night}"
        )
