
class PassportValidationError(Exception):

    def __init__(self, message="Passport validation failed"):
        self.message = message
        super().__init__(self.message)
