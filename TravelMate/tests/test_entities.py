
import unittest

from entity.bookable import Bookable
from entity.flight import Flight
from entity.hotel import Hotel
from entity.tour import Tour
from entity.customer import Customer
from entity.booking import Booking
from entity.package_booking import PackageBooking
from entity.payment import Payment


class TestTravelMateEntities(unittest.TestCase):

    def test_bookable_is_abstract(self):
        with self.assertRaises(TypeError):
            Bookable()

    def test_flight_inventory(self):
        flight = Flight(1, "AI101", "Chennai", "Delhi", None, 10, 5000)

        flight.reserve(2)
        self.assertEqual(flight.seats_available, 8)

        flight.release(2)
        self.assertEqual(flight.seats_available, 10)

    def test_hotel_inventory(self):
        hotel = Hotel(1, "Grand Palace", "Delhi", 20, 3000)

        hotel.reserve(3)
        self.assertEqual(hotel.rooms_available, 17)

        hotel.release(3)
        self.assertEqual(hotel.rooms_available, 20)

    def test_tour_inventory(self):
        tour = Tour(1, "City Tour", "Delhi", 15, 1000)

        tour.reserve(5)
        self.assertEqual(tour.slots_available, 10)

        tour.release(5)
        self.assertEqual(tour.slots_available, 15)

    def test_customer_itinerary(self):
        customer = Customer(1, "Sriram", "sriram@gmail.com")

        booking = "Booking 101"
        customer.add_to_itinerary(booking)

        self.assertEqual(len(customer.itinerary), 1)

        customer.remove_from_itinerary(booking)
        self.assertEqual(len(customer.itinerary), 0)

    def test_booking_is_abstract(self):
        with self.assertRaises(TypeError):
            Booking()

    def test_package_booking_calculation(self):
        flight = Flight(1, "AI101", "Chennai", "Delhi", None, 20, 5000)
        hotel = Hotel(1, "Grand Palace", "Delhi", 10, 3000)
        tour = Tour(1, "City Tour", "Delhi", 15, 1000)

        package = PackageBooking(
            booking_id=1,
            customer_id=101,
            flight=flight,
            hotel=hotel,
            tour=tour,
            passengers=2,
            nights=3,
            tour_quantity=2,
            package_discount=10
        )

        self.assertEqual(package.total_amount, 18900.0)

    def test_payment_status(self):
        payment = Payment(1, 101, 18900, "UPI")

        payment.mark_successful()
        self.assertEqual(payment.payment_status, "Successful")

        payment.mark_refunded()
        self.assertEqual(payment.payment_status, "Refunded")


if __name__ == "__main__":
    unittest.main()
