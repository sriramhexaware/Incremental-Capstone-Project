
class BookingCancellationError(Exception):

    def __init__(self, message="Booking cancellation failed"):
        self.message = message
        super().__init__(self.message)
