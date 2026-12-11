
from datetime import datetime

from entity.bookable import Bookable


class Flight(Bookable):

    def __init__(
        self,
        flight_id=None,
        flight_number="",
        origin="",
        destination="",
        departure_time=None,
        seats_available=0,
        price=0.0
    ):
        self.flight_id = flight_id
        self.flight_number = flight_number
        self.origin = origin
        self.destination = destination
        self.departure_time = departure_time
        self.seats_available = seats_available
        self.price = price

    @property
    def flight_id(self):
        return self._flight_id

    @flight_id.setter
    def flight_id(self, value):
        self._flight_id = value

    @property
    def flight_number(self):
        return self._flight_number

    @flight_number.setter
    def flight_number(self, value):
        self._flight_number = value

    @property
    def origin(self):
        return self._origin

    @origin.setter
    def origin(self, value):
        self._origin = value

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        self._destination = value

    @property
    def departure_time(self):
        return self._departure_time

    @departure_time.setter
    def departure_time(self, value):
        if value is not None and not isinstance(value, datetime):
            raise ValueError("Departure time must be a datetime value")
        self._departure_time = value

    @property
    def seats_available(self):
        return self._seats_available

    @seats_available.setter
    def seats_available(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Available seats cannot be negative")
        self._seats_available = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Flight price cannot be negative")
        self._price = float(value)

    def check_availability(self, quantity: int) -> bool:
        if quantity <= 0:
            raise ValueError("Seat quantity must be greater than zero")

        return self.seats_available >= quantity

    def reserve(self, quantity: int) -> None:
        if not self.check_availability(quantity):
            raise ValueError("Not enough seats available")

        self.seats_available -= quantity

    def release(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Seat quantity must be greater than zero")

        self.seats_available += quantity

    def __str__(self):
        return (
            f"Flight ID: {self.flight_id}\n"
            f"Flight Number: {self.flight_number}\n"
            f"Route: {self.origin} to {self.destination}\n"
            f"Departure: {self.departure_time}\n"
            f"Seats Available: {self.seats_available}\n"
            f"Price: {self.price}"
        )
