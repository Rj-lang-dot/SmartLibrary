class BookNotFoundError(Exception):
    """Raised when a book is not found in the library."""
    pass

class MemberNotFoundError(Exception):
    """Raised when a member is not found in the library."""
    pass

class BookNotAvailableError(Exception):
    """Raised when a book has no available copies for borrowing."""
    pass
