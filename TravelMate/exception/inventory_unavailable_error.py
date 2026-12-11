
class InventoryUnavailableError(Exception):

    def __init__(self, message="Requested inventory is not available"):
        self.message = message
        super().__init__(self.message)
