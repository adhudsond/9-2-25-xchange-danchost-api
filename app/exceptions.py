
class DBConnectionError(Exception):
    """Raised when a database connection or creation fails."""
    pass

class ORMError(Exception):
    """Raised when an operational issue occurs with database queries."""

    def __init__(self, error:str) -> None:
        super().__init__(error)

class NotFoundError(ORMError):
    """Raised when an object is not found in the database."""
    def __init__(self, object:str):
        super().__init__(f"{object} was not found.")

class RequestBodyNotAllowed(Exception):
    """Raised when a GET request includes a body"""
    def __init__(self, method):
        self.method = method
