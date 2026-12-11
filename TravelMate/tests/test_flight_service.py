
import unittest

from dao.flight_service import FlightService
from entity.flight import Flight


class TestFlightService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.service = FlightService()

    def test_get_all_flights(self):

        flights = self.service.get_all_flights()

        self.assertIsInstance(flights, list)

        for flight in flights:
            self.assertIsInstance(flight, Flight)

    def test_get_flight_by_id(self):

        flights = self.service.get_all_flights()

        if not flights:
            self.skipTest("No flights available in database")

        flight_id = flights[0].flight_id

        flight = self.service.get_flight_by_id(flight_id)

        self.assertIsNotNone(flight)
        self.assertEqual(flight.flight_id, flight_id)

    def test_get_invalid_flight_id(self):

        flight = self.service.get_flight_by_id(-1)

        self.assertIsNone(flight)


if __name__ == "__main__":
    unittest.main()
