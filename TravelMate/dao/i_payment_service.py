
from abc import ABC, abstractmethod


class IPaymentService(ABC):

    @abstractmethod
    def process_payment(self, payment_data):
        pass

    @abstractmethod
    def get_payment_by_id(self, payment_id):
        pass

    @abstractmethod
    def get_payment_by_booking(self, booking_id):
        pass

    @abstractmethod
    def verify_payment(self, booking_id, amount):
        pass
