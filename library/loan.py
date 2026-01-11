from datetime import date

class Loan:
    """
    Represents a borrowing event in the library.

    Attributes:
        book (Book): The borrowed book object.
        member (Member): The member who borrowed the book.
        date_borrowed (date): The date when the book was borrowed.

    Methods:
        to_dict(): Convert loan info to dictionary.
    """

    def __init__(self, book, member):
        self.book = book
        self.member = member
        self.date_borrowed = date.today()

    def to_dict(self):
        """
        Convert loan info to dictionary.

        Returns:
            dict: Dictionary with book_id, member_id, and date_borrowed.
        """
        return {
            "book_id": self.book.id,
            "member_id": self.member.id,
            "date_borrowed": str(self.date_borrowed)
        }

    def __str__(self):
        """Return readable string for the loan."""
        return f"{self.member.id} borrowed {self.book.id} on {self.date_borrowed}"
