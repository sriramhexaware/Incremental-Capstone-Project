
class PaymentMismatchError(Exception):

    def __init__(self, message="Payment amount does not match booking amount"):
        self.message = message
        super().__init__(self.message)
