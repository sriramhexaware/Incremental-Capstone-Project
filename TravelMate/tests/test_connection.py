import unittest

from util.db_connection import DBConnection


class TestDatabaseConnection(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.connection = DBConnection.get_connection()

    def test_database_connection(self):

        self.assertIsNotNone(self.connection)

    def test_database_name(self):

        cursor = self.connection.cursor()

        cursor.execute("SELECT DB_NAME()")

        database_name = cursor.fetchone()[0]

        cursor.close()

        self.assertEqual(database_name, "TravelMateDB")

    def test_server_name(self):

        cursor = self.connection.cursor()

        cursor.execute("SELECT @@SERVERNAME")

        server_name = cursor.fetchone()[0]

        cursor.close()

        self.assertIsNotNone(server_name)

        print("Connected Server:", server_name)

    @classmethod
    def tearDownClass(cls):
        DBConnection.close_connection()


if __name__ == "__main__":
    unittest.main()