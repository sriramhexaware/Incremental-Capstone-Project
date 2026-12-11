
from datetime import datetime


class Payment:

    def __init__(
        self,
        payment_id=None,
        booking_id=None,
        amount=0.0,
        payment_method="",
        payment_status="Pending",
        transaction_date=None,
        transaction_reference=""
    ):
        self.payment_id = payment_id
        self.booking_id = booking_id
        self.amount = amount
        self.payment_method = payment_method
        self.payment_status = payment_status
        self.transaction_date = transaction_date or datetime.now()
        self.transaction_reference = transaction_reference

    @property
    def payment_id(self):
        return self._payment_id

    @payment_id.setter
    def payment_id(self, value):
        self._payment_id = value

    @property
    def booking_id(self):
        return self._booking_id

    @booking_id.setter
    def booking_id(self, value):
        self._booking_id = value

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        if value < 0:
            raise ValueError("Payment amount cannot be negative")
        self._amount = float(value)

    @property
    def payment_method(self):
        return self._payment_method

    @payment_method.setter
    def payment_method(self, value):
        self._payment_method = value

    @property
    def payment_status(self):
        return self._payment_status

    @payment_status.setter
    def payment_status(self, value):
        allowed_statuses = ["Pending", "Successful", "Failed", "Refunded"]

        if value not in allowed_statuses:
            raise ValueError("Invalid payment status")

        self._payment_status = value

    @property
    def transaction_date(self):
        return self._transaction_date

    @transaction_date.setter
    def transaction_date(self, value):
        self._transaction_date = value

    @property
    def transaction_reference(self):
        return self._transaction_reference

    @transaction_reference.setter
    def transaction_reference(self, value):
        self._transaction_reference = value

    def mark_successful(self):
        self.payment_status = "Successful"

    def mark_failed(self):
        self.payment_status = "Failed"

    def mark_refunded(self):
        if self.payment_status != "Successful":
            raise ValueError(
                "Only successful payments can be refunded"
            )

        self.payment_status = "Refunded"

    def __str__(self):
        return (
            f"Payment ID: {self.payment_id}\n"
            f"Booking ID: {self.booking_id}\n"
            f"Amount: {self.amount}\n"
            f"Payment Method: {self.payment_method}\n"
            f"Payment Status: {self.payment_status}\n"
            f"Transaction Date: {self.transaction_date}\n"
            f"Transaction Reference: {self.transaction_reference}"
        )
