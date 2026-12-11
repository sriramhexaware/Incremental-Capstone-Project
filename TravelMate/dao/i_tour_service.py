
from abc import ABC, abstractmethod


class ITourService(ABC):

    @abstractmethod
    def get_tour_by_id(self, tour_id):
        pass

    @abstractmethod
    def get_all_tours(self):
        pass

    @abstractmethod
    def add_tour(self, tour_data):
        pass

    @abstractmethod
    def update_tour(self, tour_data):
        pass

    @abstractmethod
    def delete_tour(self, tour_id):
        pass
