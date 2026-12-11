import pyodbc

from util.property_util import PropertyUtil


class DBConnection:

    connection = None

    @classmethod
    def get_connection(cls):

        if cls.connection is not None:

            try:
                cursor = cls.connection.cursor()
                cursor.execute("SELECT 1")
                cursor.close()

                return cls.connection

            except pyodbc.Error:
                try:
                    cls.connection.close()
                except pyodbc.Error:
                    pass

                cls.connection = None

        connection_string = PropertyUtil.get_property_string()

        try:
            cls.connection = pyodbc.connect(
                connection_string,
                timeout=10
            )

            return cls.connection

        except pyodbc.Error as error:
            cls.connection = None
            raise ConnectionError(
                f"Unable to connect to TravelMateDB: {error}"
            ) from error

    @classmethod
    def close_connection(cls):

        if cls.connection is not None:

            try:
                cls.connection.close()

            finally:
                cls.connection = None