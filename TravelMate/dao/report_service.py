
from util.db_connection import DBConnection


class ReportService:

    def _fetch_all(self, query, *params):
        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(query, *params)

            columns = [column[0] for column in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        finally:
            cursor.close()

    def get_most_popular_destinations(self):
        query = """
            SELECT Destination AS Destination,
                   COUNT(*) AS BookingCount
            FROM Booking B
            INNER JOIN Flight F
                ON B.BookingType = 'Flight'
                AND B.ReferenceID = F.FlightID
            WHERE B.Status = 'Confirmed'
            GROUP BY Destination

            UNION ALL

            SELECT City AS Destination,
                   COUNT(*) AS BookingCount
            FROM Booking B
            INNER JOIN Hotel H
                ON B.BookingType = 'Hotel'
                AND B.ReferenceID = H.HotelID
            WHERE B.Status = 'Confirmed'
            GROUP BY City

            UNION ALL

            SELECT City AS Destination,
                   COUNT(*) AS BookingCount
            FROM Booking B
            INNER JOIN Tour T
                ON B.BookingType = 'Tour'
                AND B.ReferenceID = T.TourID
            WHERE B.Status = 'Confirmed'
            GROUP BY City
        """

        return self._fetch_all(query)

    def get_upcoming_itinerary_by_customer(self, customer_id):
        query = """
            SELECT B.BookingID,
                   B.BookingDate,
                   B.BookingType,
                   B.Status,
                   B.TotalAmount,
                   CASE
                       WHEN B.BookingType = 'Flight'
                           THEN F.Destination
                       WHEN B.BookingType = 'Hotel'
                           THEN H.City
                       WHEN B.BookingType = 'Tour'
                           THEN T.City
                   END AS Destination
            FROM Booking B
            LEFT JOIN Flight F
                ON B.BookingType = 'Flight'
                AND B.ReferenceID = F.FlightID
            LEFT JOIN Hotel H
                ON B.BookingType = 'Hotel'
                AND B.ReferenceID = H.HotelID
            LEFT JOIN Tour T
                ON B.BookingType = 'Tour'
                AND B.ReferenceID = T.TourID
            WHERE B.CustomerID = ?
              AND B.Status = 'Confirmed'
              AND B.BookingDate >= CAST(GETDATE() AS DATE)
            ORDER BY B.BookingDate
        """

        return self._fetch_all(query, customer_id)

    def get_monthly_booking_revenue(self):
        query = """
            SELECT YEAR(PaymentDate) AS RevenueYear,
                   MONTH(PaymentDate) AS RevenueMonth,
                   SUM(AmountPaid) AS TotalRevenue
            FROM Payment
            GROUP BY YEAR(PaymentDate), MONTH(PaymentDate)
            ORDER BY RevenueYear, RevenueMonth
        """

        return self._fetch_all(query)

    def get_low_inventory_alerts(self):
        query = """
            SELECT 'Flight' AS InventoryType,
                   FlightID AS ItemID,
                   FlightNumber AS ItemName,
                   SeatsAvailable AS AvailableQuantity
            FROM Flight
            WHERE SeatsAvailable <= 5

            UNION ALL

            SELECT 'Hotel',
                   HotelID,
                   HotelName,
                   RoomsAvailable
            FROM Hotel
            WHERE RoomsAvailable <= 5

            UNION ALL

            SELECT 'Tour',
                   TourID,
                   TourName,
                   SlotsAvailable
            FROM Tour
            WHERE SlotsAvailable <= 5
        """

        return self._fetch_all(query)

    def get_cancellation_rate_by_type(self):
        query = """
            SELECT BookingType,
                   COUNT(*) AS TotalBookings,
                   SUM(
                       CASE
                           WHEN Status = 'Cancelled' THEN 1
                           ELSE 0
                       END
                   ) AS CancelledBookings,
                   CAST(
                       SUM(
                           CASE
                               WHEN Status = 'Cancelled' THEN 1
                               ELSE 0
                           END
                       ) * 100.0 / NULLIF(COUNT(*), 0)
                       AS DECIMAL(10, 2)
                   ) AS CancellationRate
            FROM Booking
            GROUP BY BookingType
        """

        return self._fetch_all(query)

    def get_top_spending_customers(self):
        query = """
            SELECT TOP 5
                   C.CustomerID,
                   C.FirstName,
                   C.LastName,
                   C.Email,
                   SUM(P.AmountPaid) AS TotalSpent
            FROM Customer C
            INNER JOIN Booking B
                ON C.CustomerID = B.CustomerID
            INNER JOIN Payment P
                ON B.BookingID = P.BookingID
            GROUP BY C.CustomerID,
                     C.FirstName,
                     C.LastName,
                     C.Email
            ORDER BY TotalSpent DESC
        """

        return self._fetch_all(query)
