
from entity.booking import Booking


class PackageBooking(Booking):

    def __init__(
        self,
        booking_id=None,
        customer_id=None,
        booking_date=None,
        flight=None,
        hotel=None,
        tour=None,
        passengers=1,
        nights=1,
        tour_quantity=1,
        package_discount=0.0,
        status="Pending"
    ):
        super().__init__(
            booking_id,
            customer_id,
            booking_date,
            0.0,
            status
        )

        self.flight = flight
        self.hotel = hotel
        self.tour = tour
        self.passengers = passengers
        self.nights = nights
        self.tour_quantity = tour_quantity
        self.package_discount = package_discount

        self.calculate_total()

    @property
    def passengers(self):
        return self._passengers

    @passengers.setter
    def passengers(self, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Passengers must be greater than zero")
        self._passengers = value

    @property
    def nights(self):
        return self._nights

    @nights.setter
    def nights(self, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Nights must be greater than zero")
        self._nights = value

    @property
    def tour_quantity(self):
        return self._tour_quantity

    @tour_quantity.setter
    def tour_quantity(self, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Tour quantity must be greater than zero")
        self._tour_quantity = value

    @property
    def package_discount(self):
        return self._package_discount

    @package_discount.setter
    def package_discount(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Discount must be between 0 and 100")
        self._package_discount = float(value)

    def calculate_total(self):

        flight_amount = (
            self.flight.price * self.passengers
            if self.flight else 0
        )

        hotel_amount = (
            self.hotel.price_per_night * self.nights
            if self.hotel else 0
        )

        tour_amount = (
            self.tour.price * self.tour_quantity
            if self.tour else 0
        )

        subtotal = flight_amount + hotel_amount + tour_amount

        discount_amount = subtotal * self.package_discount / 100

        self.total_amount = subtotal - discount_amount

        return self.total_amount

    def cancel_booking(self):
        if self.status == "Cancelled":
            raise ValueError("Booking is already cancelled")

        self.status = "Cancelled"

    def __str__(self):
        return (
            f"{super().__str__()}\n"
            f"Passengers: {self.passengers}\n"
            f"Nights: {self.nights}\n"
            f"Tour Quantity: {self.tour_quantity}\n"
            f"Package Discount: {self.package_discount}%"
        )
