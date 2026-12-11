
from abc import ABC, abstractmethod


class IHotelService(ABC):

    @abstractmethod
    def get_hotel_by_id(self, hotel_id):
        pass

    @abstractmethod
    def get_all_hotels(self):
        pass

    @abstractmethod
    def add_hotel(self, hotel_data):
        pass

    @abstractmethod
    def update_hotel(self, hotel_data):
        pass

    @abstractmethod
    def delete_hotel(self, hotel_id):
        pass
