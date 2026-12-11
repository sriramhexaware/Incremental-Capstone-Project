
from abc import ABC, abstractmethod
from datetime import datetime


class Booking(ABC):

    def __init__(
        self,
        booking_id=None,
        customer_id=None,
        booking_date=None,
        total_amount=0.0,
        status="Pending"
    ):
        self.booking_id = booking_id
        self.customer_id = customer_id
        self.booking_date = booking_date or datetime.now()
        self.total_amount = total_amount
        self.status = status

    @property
    def booking_id(self):
        return self._booking_id

    @booking_id.setter
    def booking_id(self, value):
        self._booking_id = value

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        self._customer_id = value

    @property
    def booking_date(self):
        return self._booking_date

    @booking_date.setter
    def booking_date(self, value):
        self._booking_date = value

    @property
    def total_amount(self):
        return self._total_amount

    @total_amount.setter
    def total_amount(self, value):
        if value < 0:
            raise ValueError("Booking amount cannot be negative")
        self._total_amount = float(value)

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    @abstractmethod
    def calculate_total(self):
        pass

    @abstractmethod
    def cancel_booking(self):
        pass

    def __str__(self):
        return (
            f"Booking ID: {self.booking_id}\n"
            f"Customer ID: {self.customer_id}\n"
            f"Booking Date: {self.booking_date}\n"
            f"Total Amount: {self.total_amount}\n"
            f"Status: {self.status}"
        )
