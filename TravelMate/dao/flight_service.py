
import pyodbc

from dao.i_flight_service import IFlightService
from entity.flight import Flight
from util.db_connection import DBConnection


class FlightService(IFlightService):

    def get_flight_by_id(self, flight_id):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT FlightID, FlightNumber, Origin, Destination,
                       DepartureTime, SeatsAvailable, Price
                FROM Flight
                WHERE FlightID = ?
                """,
                (flight_id,)
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return Flight(
                flight_id=row[0],
                flight_number=row[1],
                origin=row[2],
                destination=row[3],
                departure_time=row[4],
                seats_available=row[5],
                price=row[6]
            )

        finally:
            cursor.close()

    def get_all_flights(self):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT FlightID, FlightNumber, Origin, Destination,
                       DepartureTime, SeatsAvailable, Price
                FROM Flight
                ORDER BY FlightID
                """
            )

            rows = cursor.fetchall()
            flights = []

            for row in rows:
                flight = Flight(
                    flight_id=row[0],
                    flight_number=row[1],
                    origin=row[2],
                    destination=row[3],
                    departure_time=row[4],
                    seats_available=row[5],
                    price=row[6]
                )

                flights.append(flight)

            return flights

        finally:
            cursor.close()

    def add_flight(self, flight_data):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO Flight
                    (FlightNumber, Origin, Destination, DepartureTime,
                     SeatsAvailable, Price)
                OUTPUT INSERTED.FlightID
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    flight_data.flight_number,
                    flight_data.origin,
                    flight_data.destination,
                    flight_data.departure_time,
                    flight_data.seats_available,
                    flight_data.price
                )
            )

            flight_id = cursor.fetchone()[0]
            connection.commit()

            flight_data.flight_id = flight_id

            return flight_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    def update_flight(self, flight_data):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE Flight
                SET FlightNumber = ?,
                    Origin = ?,
                    Destination = ?,
                    DepartureTime = ?,
                    SeatsAvailable = ?,
                    Price = ?
                WHERE FlightID = ?
                """,
                (
                    flight_data.flight_number,
                    flight_data.origin,
                    flight_data.destination,
                    flight_data.departure_time,
                    flight_data.seats_available,
                    flight_data.price,
                    flight_data.flight_id
                )
            )

            updated = cursor.rowcount > 0
            connection.commit()

            return updated

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    def delete_flight(self, flight_id):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM Flight
                WHERE FlightID = ?
                """,
                (flight_id,)
            )

            deleted = cursor.rowcount > 0
            connection.commit()

            return deleted

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
