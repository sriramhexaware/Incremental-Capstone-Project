
import unittest

from exception import (
    InventoryUnavailableError,
    InvalidBookingDateError,
    BookingCancellationError,
    RefundCalculationError,
    PassportValidationError,
    BookingNotFoundError,
    PaymentMismatchError
)


class TestTravelMateExceptions(unittest.TestCase):

    def test_inventory_unavailable(self):
        with self.assertRaises(InventoryUnavailableError):
            raise InventoryUnavailableError()

    def test_invalid_booking_date(self):
        with self.assertRaises(InvalidBookingDateError):
            raise InvalidBookingDateError()

    def test_booking_cancellation(self):
        with self.assertRaises(BookingCancellationError):
            raise BookingCancellationError()

    def test_refund_calculation(self):
        with self.assertRaises(RefundCalculationError):
            raise RefundCalculationError()

    def test_passport_validation(self):
        with self.assertRaises(PassportValidationError):
            raise PassportValidationError()

    def test_booking_not_found(self):
        with self.assertRaises(BookingNotFoundError):
            raise BookingNotFoundError()

    def test_payment_mismatch(self):
        with self.assertRaises(PaymentMismatchError):
            raise PaymentMismatchError()


if __name__ == "__main__":
    unittest.main()
