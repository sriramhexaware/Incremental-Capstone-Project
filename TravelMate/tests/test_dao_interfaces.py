
import unittest

from dao import (
    ICustomerService,
    IFlightService,
    IHotelService,
    ITourService,
    IBookingService,
    IPaymentService
)


class TestDAOInterfaces(unittest.TestCase):

    def test_customer_interface(self):
        with self.assertRaises(TypeError):
            ICustomerService()

    def test_flight_interface(self):
        with self.assertRaises(TypeError):
            IFlightService()

    def test_hotel_interface(self):
        with self.assertRaises(TypeError):
            IHotelService()

    def test_tour_interface(self):
        with self.assertRaises(TypeError):
            ITourService()

    def test_booking_interface(self):
        with self.assertRaises(TypeError):
            IBookingService()

    def test_payment_interface(self):
        with self.assertRaises(TypeError):
            IPaymentService()


if __name__ == "__main__":
    unittest.main()
