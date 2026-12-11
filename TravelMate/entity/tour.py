
from entity.bookable import Bookable


class Tour(Bookable):

    def __init__(
        self,
        tour_id=None,
        tour_name="",
        city="",
        slots_available=0,
        price=0.0
    ):
        self.tour_id = tour_id
        self.tour_name = tour_name
        self.city = city
        self.slots_available = slots_available
        self.price = price

    @property
    def tour_id(self):
        return self._tour_id

    @tour_id.setter
    def tour_id(self, value):
        self._tour_id = value

    @property
    def tour_name(self):
        return self._tour_name

    @tour_name.setter
    def tour_name(self, value):
        self._tour_name = value

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        self._city = value

    @property
    def slots_available(self):
        return self._slots_available

    @slots_available.setter
    def slots_available(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Available tour slots cannot be negative")
        self._slots_available = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Tour price cannot be negative")
        self._price = float(value)

    def check_availability(self, quantity: int) -> bool:
        if quantity <= 0:
            raise ValueError("Slot quantity must be greater than zero")

        return self.slots_available >= quantity

    def reserve(self, quantity: int) -> None:
        if not self.check_availability(quantity):
            raise ValueError("Not enough tour slots available")

        self.slots_available -= quantity

    def release(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Slot quantity must be greater than zero")

        self.slots_available += quantity

    def __str__(self):
        return (
            f"Tour ID: {self.tour_id}\n"
            f"Tour Name: {self.tour_name}\n"
            f"City: {self.city}\n"
            f"Slots Available: {self.slots_available}\n"
            f"Price: {self.price}"
        )
