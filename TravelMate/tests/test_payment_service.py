
import unittest

from dao.booking_service import BookingService
from dao.payment_service import PaymentService
from util.db_connection import DBConnection

from exception.booking_not_found_error import BookingNotFoundError
from exception.payment_mismatch_error import PaymentMismatchError


class TestPaymentService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.booking_service = BookingService()
        cls.payment_service = PaymentService()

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

        cls.booking_id = cls.booking_service.create_booking({
            "customer_id": cls.customer_id,
            "booking_type": "Hotel",
            "reference_id": cls.hotel_id
        })

        cls.booking = cls.booking_service.get_booking_by_id(
            cls.booking_id
        )

        cls.amount = float(cls.booking["TotalAmount"])

        cls.payment_id = cls.payment_service.process_payment({
            "booking_id": cls.booking_id,
            "amount": cls.amount,
            "payment_method": "UPI"
        })

    def test_process_payment(self):
        self.assertIsNotNone(self.payment_id)
        self.assertGreater(self.payment_id, 0)

    def test_get_payment_by_id(self):
        payment = self.payment_service.get_payment_by_id(
            self.payment_id
        )

        self.assertIsNotNone(payment)
        self.assertEqual(payment.payment_id, self.payment_id)
        self.assertEqual(payment.booking_id, self.booking_id)

    def test_get_payment_by_booking(self):
        payments = self.payment_service.get_payment_by_booking(
            self.booking_id
        )

        self.assertIsInstance(payments, list)
        self.assertTrue(
            any(
                payment.payment_id == self.payment_id
                for payment in payments
            )
        )

    def test_verify_payment(self):
        result = self.payment_service.verify_payment(
            self.booking_id,
            self.amount
        )

        self.assertTrue(result)

    def test_payment_amount_mismatch(self):
        with self.assertRaises(PaymentMismatchError):
            self.payment_service.process_payment({
                "booking_id": self.booking_id,
                "amount": self.amount + 100,
                "payment_method": "UPI"
            })

    def test_invalid_booking_id(self):
        with self.assertRaises(BookingNotFoundError):
            self.payment_service.verify_payment(
                -99999,
                100
            )


if __name__ == "__main__":
    unittest.main()
