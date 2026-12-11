import configparser
from pathlib import Path


class PropertyUtil:

    @staticmethod
    def get_property_string():

        config = configparser.ConfigParser()

        config_path = Path(__file__).with_name("config.ini")

        if not config_path.exists():
            raise FileNotFoundError("config.ini file not found")

        config.read(config_path)

        if "database" not in config:
            raise ValueError("Database configuration section not found")

        database_config = config["database"]

        server = database_config.get("server")
        database = database_config.get("database")
        driver = database_config.get("driver")
        username = database_config.get("username")
        password = database_config.get("password")
        trusted_connection = database_config.get("trusted_connection")
        trust_server_certificate = database_config.get(
            "trust_server_certificate"
        )
        port = database_config.get("port")

        if not server or not database or not driver:
            raise ValueError("Required database settings are missing")

        if port:
            server = f"{server},{port}"

        connection_string = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            f"DATABASE={database};"
        )

        if trusted_connection.lower() == "yes":
            connection_string += "Trusted_Connection=yes;"
        else:
            connection_string += (
                f"UID={username};"
                f"PWD={password};"
            )

        if trust_server_certificate.lower() == "yes":
            connection_string += "TrustServerCertificate=yes;"

        return connection_string