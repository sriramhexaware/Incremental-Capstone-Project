
import unittest

from dao.tour_service import TourService
from entity.tour import Tour


class TestTourService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.service = TourService()

    def test_get_all_tours(self):

        tours = self.service.get_all_tours()

        self.assertIsInstance(tours, list)

        for tour in tours:
            self.assertIsInstance(tour, Tour)

    def test_get_tour_by_id(self):

        tours = self.service.get_all_tours()

        if not tours:
            self.skipTest("No tours available in database")

        tour_id = tours[0].tour_id

        tour = self.service.get_tour_by_id(tour_id)

        self.assertIsNotNone(tour)
        self.assertEqual(tour.tour_id, tour_id)

    def test_get_invalid_tour_id(self):

        tour = self.service.get_tour_by_id(-1)

        self.assertIsNone(tour)


if __name__ == "__main__":
    unittest.main()
