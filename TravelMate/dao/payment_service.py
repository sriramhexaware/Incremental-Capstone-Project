
from dao.i_payment_service import IPaymentService
from entity.payment import Payment
from util.db_connection import DBConnection

from exception.booking_not_found_error import BookingNotFoundError
from exception.payment_mismatch_error import PaymentMismatchError


class PaymentService(IPaymentService):

    def process_payment(self, payment_data):
        if not isinstance(payment_data, dict):
            raise ValueError("Payment data must be a dictionary")

        booking_id = payment_data.get("booking_id")
        amount = payment_data.get("amount")
        payment_method = payment_data.get("payment_method")

        if not booking_id or amount is None or not payment_method:
            raise ValueError(
                "Booking ID, amount and payment method are required"
            )

        amount = float(amount)

        if amount <= 0:
            raise ValueError("Payment amount must be greater than zero")

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT TotalAmount, Status
                FROM Booking WITH (UPDLOCK, HOLDLOCK)
                WHERE BookingID = ?
                """,
                booking_id
            )

            booking = cursor.fetchone()

            if booking is None:
                raise BookingNotFoundError(
                    f"Booking ID {booking_id} was not found"
                )

            booking_amount, booking_status = booking

            if booking_amount is None:
                raise ValueError("Booking total amount is NULL.")

            if booking_status != "Confirmed":
                raise ValueError(
                    "Payment can only be processed for confirmed bookings"
                )

            if amount != float(booking_amount):
                raise PaymentMismatchError(
                    "Payment amount does not match booking total"
                )

            cursor.execute(
                """
                SELECT PaymentID
                FROM Payment
                WHERE BookingID = ?
                """,
                booking_id
            )

            existing_payment = cursor.fetchone()

            if existing_payment is not None:
                raise ValueError(
                    f"Payment already exists for Booking ID {booking_id}. "
                    f"Payment ID: {existing_payment[0]}"
                )

            cursor.execute(
                """
                INSERT INTO Payment
                    (BookingID, AmountPaid, PaymentDate, Method)
                OUTPUT INSERTED.PaymentID
                VALUES (?, ?, GETDATE(), ?)
                """,
                booking_id,
                amount,
                payment_method
            )

            payment_id = cursor.fetchone()[0]

            connection.commit()

            return payment_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    def get_payment_by_id(self, payment_id):
        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT PaymentID, BookingID, AmountPaid,
                       PaymentDate, Method
                FROM Payment
                WHERE PaymentID = ?
                """,
                payment_id
            )

            row = cursor.fetchone()

            if row is None:
                return None

            payment = Payment(
                payment_id=row[0],
                booking_id=row[1],
                amount=row[2],
                transaction_date=row[3],
                payment_method=row[4]
            )

            payment.mark_successful()
            return payment

        finally:
            cursor.close()

    def get_payment_by_booking(self, booking_id):
        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT PaymentID, BookingID, AmountPaid,
                       PaymentDate, Method
                FROM Payment
                WHERE BookingID = ?
                ORDER BY PaymentDate DESC
                """,
                booking_id
            )

            payments = []

            for row in cursor.fetchall():
                payment = Payment(
                    payment_id=row[0],
                    booking_id=row[1],
                    amount=row[2],
                    transaction_date=row[3],
                    payment_method=row[4]
                )

                payment.mark_successful()
                payments.append(payment)

            return payments

        finally:
            cursor.close()

    def verify_payment(self, booking_id, amount):
        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT TotalAmount
                FROM Booking
                WHERE BookingID = ?
                """,
                booking_id
            )

            booking = cursor.fetchone()

            if booking is None:
                raise BookingNotFoundError(
                    f"Booking ID {booking_id} was not found"
                )

            if booking[0] is None:
                raise ValueError("Booking total amount is NULL.")

            booking_amount = float(booking[0])

            if float(amount) != booking_amount:
                raise PaymentMismatchError(
                    "Provided amount does not match booking total"
                )

            cursor.execute(
                """
                SELECT COALESCE(SUM(AmountPaid), 0)
                FROM Payment
                WHERE BookingID = ?
                """,
                booking_id
            )

            total_paid = float(cursor.fetchone()[0])

            return total_paid == booking_amount

        finally:
            cursor.close()
