
import unittest

from dao.hotel_service import HotelService
from entity.hotel import Hotel


class TestHotelService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.service = HotelService()

    def test_get_all_hotels(self):

        hotels = self.service.get_all_hotels()

        self.assertIsInstance(hotels, list)

        for hotel in hotels:
            self.assertIsInstance(hotel, Hotel)

    def test_get_hotel_by_id(self):

        hotels = self.service.get_all_hotels()

        if not hotels:
            self.skipTest("No hotels available in database")

        hotel_id = hotels[0].hotel_id

        hotel = self.service.get_hotel_by_id(hotel_id)

        self.assertIsNotNone(hotel)
        self.assertEqual(hotel.hotel_id, hotel_id)

    def test_get_invalid_hotel_id(self):

        hotel = self.service.get_hotel_by_id(-1)

        self.assertIsNone(hotel)


if __name__ == "__main__":
    unittest.main()
