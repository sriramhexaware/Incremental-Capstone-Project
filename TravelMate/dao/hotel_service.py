
from dao.i_hotel_service import IHotelService
from entity.hotel import Hotel
from util.db_connection import DBConnection


class HotelService(IHotelService):

    def get_hotel_by_id(self, hotel_id):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT HotelID, HotelName, City,
                       RoomsAvailable, PricePerNight
                FROM Hotel
                WHERE HotelID = ?
                """,
                (hotel_id,)
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return Hotel(
                hotel_id=row[0],
                hotel_name=row[1],
                city=row[2],
                rooms_available=row[3],
                price_per_night=row[4]
            )

        finally:
            cursor.close()

    def get_all_hotels(self):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT HotelID, HotelName, City,
                       RoomsAvailable, PricePerNight
                FROM Hotel
                ORDER BY HotelID
                """
            )

            rows = cursor.fetchall()
            hotels = []

            for row in rows:
                hotel = Hotel(
                    hotel_id=row[0],
                    hotel_name=row[1],
                    city=row[2],
                    rooms_available=row[3],
                    price_per_night=row[4]
                )

                hotels.append(hotel)

            return hotels

        finally:
            cursor.close()

    def add_hotel(self, hotel_data):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO Hotel
                    (HotelName, City, RoomsAvailable, PricePerNight)
                OUTPUT INSERTED.HotelID
                VALUES (?, ?, ?, ?)
                """,
                (
                    hotel_data.hotel_name,
                    hotel_data.city,
                    hotel_data.rooms_available,
                    hotel_data.price_per_night
                )
            )

            hotel_id = cursor.fetchone()[0]

            connection.commit()

            hotel_data.hotel_id = hotel_id

            return hotel_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    def update_hotel(self, hotel_data):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE Hotel
                SET HotelName = ?,
                    City = ?,
                    RoomsAvailable = ?,
                    PricePerNight = ?
                WHERE HotelID = ?
                """,
                (
                    hotel_data.hotel_name,
                    hotel_data.city,
                    hotel_data.rooms_available,
                    hotel_data.price_per_night,
                    hotel_data.hotel_id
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

    def delete_hotel(self, hotel_id):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM Hotel
                WHERE HotelID = ?
                """,
                (hotel_id,)
            )

            deleted = cursor.rowcount > 0

            connection.commit()

            return deleted

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
