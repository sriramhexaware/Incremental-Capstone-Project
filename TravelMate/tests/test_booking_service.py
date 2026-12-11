
import unittest

from dao.booking_service import BookingService
from util.db_connection import DBConnection
from exception.booking_not_found_error import BookingNotFoundError


class TestBookingService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.service = BookingService()
        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                "SELECT TOP 1 CustomerID FROM Customer"
            )
            customer = cursor.fetchone()

            cursor.execute(
                """
                SELECT TOP 1 HotelID
                FROM Hotel
                WHERE RoomsAvailable > 0
                """
            )
            hotel = cursor.fetchone()

            if customer is None or hotel is None:
                raise unittest.SkipTest(
                    "Customer or available hotel data is missing"
                )

            cls.customer_id = customer[0]
            cls.hotel_id = hotel[0]

        finally:
            cursor.close()

        booking_data = {
            "customer_id": cls.customer_id,
            "booking_type": "Hotel",
            "reference_id": cls.hotel_id
        }

        cls.booking_id = cls.service.create_booking(booking_data)

    def test_create_booking(self):
        self.assertIsNotNone(self.booking_id)
        self.assertGreater(self.booking_id, 0)

    def test_get_booking_by_id(self):
        booking = self.service.get_booking_by_id(self.booking_id)

        self.assertEqual(booking["BookingID"], self.booking_id)
        self.assertEqual(booking["BookingType"], "Hotel")

    def test_get_bookings_by_customer(self):
        bookings = self.service.get_bookings_by_customer(
            self.customer_id
        )

        self.assertIsInstance(bookings, list)
        self.assertTrue(
            any(
                booking["BookingID"] == self.booking_id
                for booking in bookings
            )
        )

    def test_get_booking_itinerary(self):
        itinerary = self.service.get_booking_itinerary(
            self.booking_id
        )

        self.assertIn("booking", itinerary)
        self.assertIn("component", itinerary)

        self.assertEqual(
            itinerary["booking"]["BookingID"],
            self.booking_id
        )

    def test_cancel_booking(self):
        result = self.service.cancel_booking(self.booking_id)

        self.assertTrue(result)

        booking = self.service.get_booking_by_id(self.booking_id)

        self.assertEqual(booking["Status"], "Cancelled")

    def test_invalid_booking_id(self):
        with self.assertRaises(BookingNotFoundError):
            self.service.get_booking_by_id(-99999)


if __name__ == "__main__":
    unittest.main()
