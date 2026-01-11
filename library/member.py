class Member:
    """
    Represents a library member.

    Attributes:
        _member_id (str): Unique identifier for the member.
        _name (str): Name of the member.
        _borrowed_books (list): List of Book objects borrowed by the member.

    Methods:
        borrow_book(book): Adds a book to borrowed list if not already borrowed.
        return_book(book): Removes a book from borrowed list if it was borrowed.
        to_dict(): Converts member info to dictionary.
    """

    def __init__(self, member_id, name):
        self._member_id = member_id
        self._name = name
        self._borrowed_books = []

    @property
    def id(self):
        """str: Returns the member ID."""
        return self._member_id

    def borrow_book(self, book):
        """
        Borrow a book.

        Args:
            book (Book): Book object to borrow.

        Raises:
            Exception: If the book is already borrowed by this member.
        """
        if book in self._borrowed_books:
            raise Exception("Book already borrowed by this member")
        self._borrowed_books.append(book)

    def return_book(self, book):
        """
        Return a borrowed book.

        Args:
            book (Book): Book object to return.

        Raises:
            Exception: If the book was not borrowed by this member.
        """
        if book not in self._borrowed_books:
            raise Exception("This book was not borrowed by the member")
        self._borrowed_books.remove(book)

    def to_dict(self):
        """
        Convert member info to a dictionary.

        Returns:
            dict: Dictionary with member ID, name, and borrowed book IDs.
        """
        return {
            "id": self._member_id,
            "name": self._name,
            "borrowed_books": [book.id for book in self._borrowed_books]
        }

    def __str__(self):
        """Return readable string for the member."""
        return f"Member {self._name} ({self._member_id})"
