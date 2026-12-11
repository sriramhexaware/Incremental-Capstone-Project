
class Customer:

    def __init__(
        self,
        customer_id=None,
        first_name="",
        last_name="",
        email="",
        passport_number="",
        itinerary=None
    ):
        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.passport_number = passport_number
        self.itinerary = itinerary if itinerary is not None else []

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        self._customer_id = value

    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        self._first_name = value

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        self._last_name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def passport_number(self):
        return self._passport_number

    @passport_number.setter
    def passport_number(self, value):
        self._passport_number = value

    @property
    def itinerary(self):
        return self._itinerary

    @itinerary.setter
    def itinerary(self, value):
        if not isinstance(value, list):
            raise ValueError("Itinerary must be a list")

        self._itinerary = value

    def add_to_itinerary(self, booking):
        self.itinerary.append(booking)

    def remove_from_itinerary(self, booking):
        if booking in self.itinerary:
            self.itinerary.remove(booking)

    def display_details(self):
        print(self)

    def __str__(self):
        return (
            f"Customer ID: {self.customer_id}\n"
            f"First Name: {self.first_name}\n"
            f"Last Name: {self.last_name}\n"
            f"Email: {self.email}\n"
            f"Passport Number: {self.passport_number}\n"
            f"Itinerary Items: {len(self.itinerary)}"
        )
