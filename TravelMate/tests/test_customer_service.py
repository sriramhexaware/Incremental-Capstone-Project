
import unittest

from dao.customer_service import CustomerService
from entity.customer import Customer


class TestCustomerService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.service = CustomerService()

    def test_get_all_customers(self):
        customers = self.service.get_all_customers()

        self.assertIsInstance(customers, list)

        for customer in customers:
            self.assertIsInstance(customer, Customer)

    def test_get_customer_by_id(self):
        customers = self.service.get_all_customers()

        if customers:
            customer_id = customers[0].customer_id
            customer = self.service.get_customer_by_id(customer_id)

            self.assertIsNotNone(customer)
            self.assertEqual(customer.customer_id, customer_id)
        else:
            self.skipTest("No customers available in database")

    def test_get_invalid_customer_id(self):
        customer = self.service.get_customer_by_id(-1)

        self.assertIsNone(customer)


if __name__ == "__main__":
    unittest.main()
