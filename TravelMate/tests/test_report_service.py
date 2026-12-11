
import unittest

from dao.report_service import ReportService


class TestReportService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.report_service = ReportService()

    def test_get_most_popular_destinations(self):
        result = self.report_service.get_most_popular_destinations()

        self.assertIsInstance(result, list)

        if result:
            self.assertIn("Destination", result[0])
            self.assertIn("BookingCount", result[0])

    def test_get_upcoming_itinerary_by_customer(self):
        result = self.report_service.get_upcoming_itinerary_by_customer(
            1
        )

        self.assertIsInstance(result, list)

        if result:
            self.assertIn("BookingID", result[0])
            self.assertIn("Destination", result[0])

    def test_get_monthly_booking_revenue(self):
        result = self.report_service.get_monthly_booking_revenue()

        self.assertIsInstance(result, list)

        if result:
            self.assertIn("RevenueYear", result[0])
            self.assertIn("RevenueMonth", result[0])
            self.assertIn("TotalRevenue", result[0])

    def test_get_low_inventory_alerts(self):
        result = self.report_service.get_low_inventory_alerts()

        self.assertIsInstance(result, list)

        if result:
            self.assertIn("InventoryType", result[0])
            self.assertIn("AvailableQuantity", result[0])

    def test_get_cancellation_rate_by_type(self):
        result = self.report_service.get_cancellation_rate_by_type()

        self.assertIsInstance(result, list)

        if result:
            self.assertIn("BookingType", result[0])
            self.assertIn("CancellationRate", result[0])

    def test_get_top_spending_customers(self):
        result = self.report_service.get_top_spending_customers()

        self.assertIsInstance(result, list)

        if result:
            self.assertIn("CustomerID", result[0])
            self.assertIn("TotalSpent", result[0])


if __name__ == "__main__":
    unittest.main()
