

class ActionPermissionError(Exception):
    """Exception raised for channel permission error."""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class ActionCommunicationError(Exception):
    """Exception raised for communication error with the Pelican API."""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class ConfigError(Exception):
    """Exception raised if an error within the config is detected."""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)