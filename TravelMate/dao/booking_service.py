
from datetime import date, datetime

from dao.i_booking_service import IBookingService
from util.db_connection import DBConnection

from exception.booking_not_found_error import BookingNotFoundError
from exception.booking_cancellation_error import BookingCancellationError
from exception.invalid_booking_date_error import InvalidBookingDateError


class BookingService(IBookingService):

    COMPONENTS = {
        "flight": {
            "table": "Flight",
            "id_column": "FlightID",
            "inventory_column": "SeatsAvailable",
            "price_column": "Price"
        },
        "hotel": {
            "table": "Hotel",
            "id_column": "HotelID",
            "inventory_column": "RoomsAvailable",
            "price_column": "PricePerNight"
        },
        "tour": {
            "table": "Tour",
            "id_column": "TourID",
            "inventory_column": "SlotsAvailable",
            "price_column": "Price"
        }
    }

    def _get_component(self, booking_type):
        component = self.COMPONENTS.get(str(booking_type).lower())

        if component is None:
            raise ValueError("Booking type must be Flight, Hotel or Tour")

        return component

    def _row_to_dict(self, cursor, row):
        if row is None:
            return None

        columns = [column[0] for column in cursor.description]
        return dict(zip(columns, row))

    def create_booking(self, booking_data):
        if not isinstance(booking_data, dict):
            raise ValueError("Booking data must be a dictionary")

        customer_id = booking_data.get("customer_id")
        booking_type = booking_data.get("booking_type")
        reference_id = booking_data.get("reference_id")
        booking_date = booking_data.get("booking_date")

        if not customer_id or not reference_id:
            raise ValueError("Customer ID and Reference ID are required")

        component = self._get_component(booking_type)

        if booking_date is None:
            booking_date = date.today()
        elif isinstance(booking_date, datetime):
            booking_date = booking_date.date()
        elif not isinstance(booking_date, date):
            raise ValueError("Invalid booking date")

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                "SELECT CustomerID FROM Customer WHERE CustomerID = ?",
                customer_id
            )

            if cursor.fetchone() is None:
                raise ValueError("Customer does not exist")

            query = f"""
                SELECT {component['price_column']},
                       {component['inventory_column']}
                FROM {component['table']}
                WHERE {component['id_column']} = ?
            """

            cursor.execute(query, reference_id)
            component_data = cursor.fetchone()

            if component_data is None:
                raise ValueError("Selected component does not exist")

            price, available = component_data

            if available <= 0:
                raise ValueError("Selected component is unavailable")

            if booking_type.lower() == "flight":
                cursor.execute(
                    """
                    SELECT DepartureTime
                    FROM Flight
                    WHERE FlightID = ?
                    """,
                    reference_id
                )

                departure_time = cursor.fetchone()[0]

                if booking_date >= departure_time.date():
                    raise InvalidBookingDateError(
                        "Booking date must be before the flight departure date"
                    )

            update_query = f"""
                UPDATE {component['table']}
                SET {component['inventory_column']} =
                    {component['inventory_column']} - 1
                WHERE {component['id_column']} = ?
                  AND {component['inventory_column']} > 0
            """

            cursor.execute(update_query, reference_id)

            if cursor.rowcount == 0:
                raise ValueError("Inventory is no longer available")

            cursor.execute(
                """
                INSERT INTO Booking
                    (CustomerID, BookingDate, BookingType,
                     ReferenceID, Status, TotalAmount)
                OUTPUT INSERTED.BookingID
                VALUES (?, ?, ?, ?, 'Confirmed', ?)
                """,
                customer_id,
                booking_date,
                booking_type.capitalize(),
                reference_id,
                price
            )

            booking_id = cursor.fetchone()[0]
            connection.commit()

            return booking_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    def get_booking_by_id(self, booking_id):
        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT BookingID, CustomerID, BookingDate,
                       BookingType, ReferenceID, Status, TotalAmount
                FROM Booking
                WHERE BookingID = ?
                """,
                booking_id
            )

            result = self._row_to_dict(cursor, cursor.fetchone())

            if result is None:
                raise BookingNotFoundError(
                    f"Booking ID {booking_id} was not found"
                )

            return result

        finally:
            cursor.close()

    def get_bookings_by_customer(self, customer_id):
        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT BookingID, CustomerID, BookingDate,
                       BookingType, ReferenceID, Status, TotalAmount
                FROM Booking
                WHERE CustomerID = ?
                ORDER BY BookingDate DESC
                """,
                customer_id
            )

            columns = [column[0] for column in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        finally:
            cursor.close()

    def cancel_booking(self, booking_id):
        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT BookingType, ReferenceID, Status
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

            booking_type, reference_id, status = booking

            if status in ("Cancelled", "Completed"):
                raise BookingCancellationError(
                    f"Cannot cancel a booking with status {status}"
                )

            component = self._get_component(booking_type)

            cursor.execute(
                f"""
                UPDATE {component['table']}
                SET {component['inventory_column']} =
                    {component['inventory_column']} + 1
                WHERE {component['id_column']} = ?
                """,
                reference_id
            )

            cursor.execute(
                """
                UPDATE Booking
                SET Status = 'Cancelled'
                WHERE BookingID = ?
                """,
                booking_id
            )

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    def get_booking_itinerary(self, booking_id):
        booking = self.get_booking_by_id(booking_id)

        component = self._get_component(booking["BookingType"])

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            query = f"""
                SELECT *
                FROM {component['table']}
                WHERE {component['id_column']} = ?
            """

            cursor.execute(query, booking["ReferenceID"])

            component_details = self._row_to_dict(
                cursor,
                cursor.fetchone()
            )

            return {
                "booking": booking,
                "component": component_details
            }

        finally:
            cursor.close()
