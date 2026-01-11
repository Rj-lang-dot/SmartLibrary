from abc import ABC, abstractmethod

class Book(ABC):
    """
    Abstract base class for all books.
    """

    def __init__(self, book_id, title, author):
        self._id = book_id
        self._title = title
        self._author = author

    @property
    def id(self):
        return self._id

    @abstractmethod
    def borrow(self):
        pass

    @abstractmethod
    def return_book(self):
        pass

    @abstractmethod
    def to_dict(self):
        pass

    def __str__(self):
        return f"{self._title} by {self._author}"

    def __eq__(self, other):
        return isinstance(other, Book) and self._id == other._id
class PhysicalBook(Book):
    """
    Represents a physical book.
    """

    def __init__(self, book_id, title, author, available_copies):
        super().__init__(book_id, title, author)
        self._available_copies = available_copies

    def borrow(self):
        if self._available_copies <= 0:
            raise Exception("No copies available")
        self._available_copies -= 1

    def return_book(self):
        self._available_copies += 1

    def to_dict(self):
        return {
            "type": "physical",
            "id": self._id,
            "title": self._title,
            "author": self._author,
            "available_copies": self._available_copies
        }


class EBook(Book):
    """
    Represents an electronic book.
    """

    def __init__(self, book_id, title, author, file_size_mb):
        super().__init__(book_id, title, author)
        self._file_size_mb = file_size_mb

    def borrow(self):
        pass  # Unlimited access

    def return_book(self):
        pass

    def to_dict(self):
        return {
            "type": "ebook",
            "id": self._id,
            "title": self._title,
            "author": self._author,
            "file_size_mb": self._file_size_mb
        }
