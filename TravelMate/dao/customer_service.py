
import pyodbc

from dao.i_customer_service import ICustomerService
from entity.customer import Customer
from util.db_connection import DBConnection


class CustomerService(ICustomerService):

    def get_customer_by_id(self, customer_id):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT CustomerID, FirstName, LastName, Email, PassportNumber
                FROM Customer
                WHERE CustomerID = ?
                """,
                (customer_id,)
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return Customer(
                customer_id=row[0],
                first_name=row[1],
                last_name=row[2],
                email=row[3],
                passport_number=row[4]
            )

        finally:
            cursor.close()

    def get_all_customers(self):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT CustomerID, FirstName, LastName, Email, PassportNumber
                FROM Customer
                ORDER BY CustomerID
                """
            )

            rows = cursor.fetchall()

            customers = []

            for row in rows:
                customer = Customer(
                    customer_id=row[0],
                    first_name=row[1],
                    last_name=row[2],
                    email=row[3],
                    passport_number=row[4]
                )

                customers.append(customer)

            return customers

        finally:
            cursor.close()

    def add_customer(self, customer_data):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO Customer
                    (FirstName, LastName, Email, PassportNumber)
                OUTPUT INSERTED.CustomerID
                VALUES (?, ?, ?, ?)
                """,
                (
                    customer_data.first_name,
                    customer_data.last_name,
                    customer_data.email,
                    customer_data.passport_number
                )
            )

            customer_id = cursor.fetchone()[0]

            connection.commit()

            customer_data.customer_id = customer_id

            return customer_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    def update_customer(self, customer_data):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE Customer
                SET FirstName = ?,
                    LastName = ?,
                    Email = ?,
                    PassportNumber = ?
                WHERE CustomerID = ?
                """,
                (
                    customer_data.first_name,
                    customer_data.last_name,
                    customer_data.email,
                    customer_data.passport_number,
                    customer_data.customer_id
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

    def delete_customer(self, customer_id):

        connection = DBConnection.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM Customer
                WHERE CustomerID = ?
                """,
                (customer_id,)
            )

            deleted = cursor.rowcount > 0

            connection.commit()

            return deleted

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
