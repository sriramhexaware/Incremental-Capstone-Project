
from abc import ABC, abstractmethod


class Bookable(ABC):

    @abstractmethod
    def check_availability(self, quantity: int) -> bool:
        pass

    @abstractmethod
    def reserve(self, quantity: int) -> None:
        pass

    @abstractmethod
    def release(self, quantity: int) -> None:
        pass
