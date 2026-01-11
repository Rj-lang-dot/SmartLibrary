import json
from library.book import PhysicalBook, EBook
from library.member import Member
from library.loan import Loan
from library.exceptions import (
    BookNotFoundError,
    MemberNotFoundError,
    BookNotAvailableError
)

class Library:
    """
    Represents the Smart Library system and controls all library operations.

    Attributes:
        _books (dict): Dictionary of book_id -> Book objects.
        _members (dict): Dictionary of member_id -> Member objects.
        _loans (list): List of Loan objects representing borrowing events.

    Methods:
        add_book(book): Add a book to the library.
        add_member(member): Add a member to the library.
        borrow_book(member_id, book_id): Borrow a book for a member.
        return_book(member_id, book_id): Return a borrowed book.
        save_to_file(filename): Save library data to a JSON file.
        load_from_file(filename): Load library data from a JSON file.
    """

    def __init__(self):
        """Initialize an empty library with no books, members, or loans."""
        self._books = {}
        self._members = {}
        self._loans = []

    def add_book(self, book):
        """
        Add a book to the library.

        Args:
            book (Book): The Book object to add.
        """
        self._books[book.id] = book

    def add_member(self, member):
        """
        Add a member to the library.

        Args:
            member (Member): The Member object to add.
        """
        self._members[member.id] = member

    def borrow_book(self, member_id, book_id):
        """
        Borrow a book for a member and create a Loan event.

        Args:
            member_id (str): ID of the member borrowing the book.
            book_id (str): ID of the book to borrow.

        Raises:
            BookNotFoundError: If the book ID does not exist.
            MemberNotFoundError: If the member ID does not exist.
            BookNotAvailableError: If the book has no available copies.
        """
        if book_id not in self._books:
            raise BookNotFoundError("Book not found")

        if member_id not in self._members:
            raise MemberNotFoundError("Member not found")

        book = self._books[book_id]
        member = self._members[member_id]

        try:
            book.borrow()
        except Exception:
            raise BookNotAvailableError("No copies available")

        member.borrow_book(book)
        self._loans.append(Loan(book, member))

    def return_book(self, member_id, book_id):
        """
        Return a borrowed book.

        Args:
            member_id (str): ID of the member returning the book.
            book_id (str): ID of the book to return.

        Raises:
            BookNotFoundError: If the book ID does not exist.
            MemberNotFoundError: If the member ID does not exist.
        """
        if book_id not in self._books:
            raise BookNotFoundError("Book not found")

        if member_id not in self._members:
            raise MemberNotFoundError("Member not found")

        book = self._books[book_id]
        member = self._members[member_id]

        member.return_book(book)
        book.return_book()

    def save_to_file(self, filename):
        """
        Save the library data (books, members, loans) to a JSON file.

        Args:
            filename (str): The filename to save the JSON data.
        """
        data = {
            "books": [book.to_dict() for book in self._books.values()],
            "members": [member.to_dict() for member in self._members.values()],
            "loans": [loan.to_dict() for loan in self._loans]
        }

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_from_file(self, filename):
        """
        Load library data (books, members) from a JSON file.

        Args:
            filename (str): The filename to read JSON data from.

        Notes:
            Clears existing books, members, and loans before loading.
        """
        with open(filename, "r") as file:
            data = json.load(file)

        self._books.clear()
        self._members.clear()
        self._loans.clear()

        # Load books
        for b in data["books"]:
            if b["type"] == "physical":
                book = PhysicalBook(
                    b["id"], b["title"], b["author"], b["available_copies"]
                )
            else:
                book = EBook(
                    b["id"], b["title"], b["author"], b["file_size_mb"]
                )
            self._books[book.id] = book

        # Load members
        for m in data["members"]:
            member = Member(m["id"], m["name"])
            self._members[member.id] = member
