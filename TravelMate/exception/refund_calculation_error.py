
class RefundCalculationError(Exception):

    def __init__(self, message="Unable to calculate refund"):
        self.message = message
        super().__init__(self.message)
