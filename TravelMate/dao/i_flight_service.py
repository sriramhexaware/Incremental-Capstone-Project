
from abc import ABC, abstractmethod


class IFlightService(ABC):

    @abstractmethod
    def get_flight_by_id(self, flight_id):
        pass

    @abstractmethod
    def get_all_flights(self):
        pass

    @abstractmethod
    def add_flight(self, flight_data):
        pass

    @abstractmethod
    def update_flight(self, flight_data):
        pass

    @abstractmethod
    def delete_flight(self, flight_id):
        pass
