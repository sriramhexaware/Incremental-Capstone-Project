
from abc import ABC, abstractmethod


class IBookingService(ABC):

    @abstractmethod
    def create_booking(self, booking_data):
        pass

    @abstractmethod
    def get_booking_by_id(self, booking_id):
        pass

    @abstractmethod
    def get_bookings_by_customer(self, customer_id):
        pass

    @abstractmethod
    def cancel_booking(self, booking_id):
        pass

    @abstractmethod
    def get_booking_itinerary(self, booking_id):
        pass
