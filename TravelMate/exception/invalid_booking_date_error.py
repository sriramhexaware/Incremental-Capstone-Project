
class InvalidBookingDateError(Exception):

    def __init__(self, message="Invalid booking date"):
        self.message = message
        super().__init__(self.message)
