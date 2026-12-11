
from dao.i_tour_service import ITourService
from entity.tour import Tour
from util.db_connection import DBConnection


class TourService(ITourService):

    def get_tour_by_id(self, tour_id):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT TourID, TourName, City, SlotsAvailable, Price
                FROM Tour
                WHERE TourID = ?
                """,
                (tour_id,)
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return Tour(
                tour_id=row[0],
                tour_name=row[1],
                city=row[2],
                slots_available=row[3],
                price=row[4]
            )

        finally:
            cursor.close()

    def get_all_tours(self):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT TourID, TourName, City, SlotsAvailable, Price
                FROM Tour
                ORDER BY TourID
                """
            )

            rows = cursor.fetchall()
            tours = []

            for row in rows:
                tour = Tour(
                    tour_id=row[0],
                    tour_name=row[1],
                    city=row[2],
                    slots_available=row[3],
                    price=row[4]
                )

                tours.append(tour)

            return tours

        finally:
            cursor.close()

    def add_tour(self, tour_data):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO Tour
                    (TourName, City, SlotsAvailable, Price)
                OUTPUT INSERTED.TourID
                VALUES (?, ?, ?, ?)
                """,
                (
                    tour_data.tour_name,
                    tour_data.city,
                    tour_data.slots_available,
                    tour_data.price
                )
            )

            tour_id = cursor.fetchone()[0]

            connection.commit()

            tour_data.tour_id = tour_id

            return tour_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    def update_tour(self, tour_data):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE Tour
                SET TourName = ?,
                    City = ?,
                    SlotsAvailable = ?,
                    Price = ?
                WHERE TourID = ?
                """,
                (
                    tour_data.tour_name,
                    tour_data.city,
                    tour_data.slots_available,
                    tour_data.price,
                    tour_data.tour_id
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

    def delete_tour(self, tour_id):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM Tour
                WHERE TourID = ?
                """,
                (tour_id,)
            )

            deleted = cursor.rowcount > 0

            connection.commit()

            return deleted

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
