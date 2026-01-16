import pytest
from library.library import Library
from library.book import PhysicalBook, EBook
from library.member import Member
from library.exceptions import BookNotFoundError, MemberNotFoundError, BookNotAvailableError

# ---------- Fixtures ----------
@pytest.fixture
def sample_library():
    lib = Library()
    lib.add_member(Member("M1", "Roshini"))
    lib.add_book(PhysicalBook("B1", "Python Basics", "Guido", 2))
    lib.add_book(EBook("E1", "Python Advanced", "Guido", 5.0))
    return lib

# ---------- Tests ----------
def test_add_member(sample_library):
    member = Member("M2", "Alice")
    sample_library.add_member(member)
    assert "M2" in sample_library._members

def test_add_book(sample_library):
    book = PhysicalBook("B2", "OOP Concepts", "Guido", 1)
    sample_library.add_book(book)
    assert "B2" in sample_library._books

def test_borrow_physical_book(sample_library):
    sample_library.borrow_book("M1", "B1")
    book = sample_library._books["B1"]
    member = sample_library._members["M1"]
    assert book._available_copies == 1
    assert book in member._borrowed_books

def test_borrow_ebook(sample_library):
    sample_library.borrow_book("M1", "E1")
    book = sample_library._books["E1"]
    member = sample_library._members["M1"]
    # EBook availability does not change
    assert book._file_size_mb == 5.0
    assert book in member._borrowed_books

def test_borrow_unavailable_book(sample_library):
    # Borrow all copies first
    sample_library.borrow_book("M1", "B1")
    member2 = Member("M2", "Alice")
    sample_library.add_member(member2)
    sample_library.borrow_book("M2", "B1")
    # Next borrow should raise error
    member3 = Member("M3", "Bob")
    sample_library.add_member(member3)
    with pytest.raises(BookNotAvailableError):
        sample_library.borrow_book("M3", "B1")

def test_return_book(sample_library):
    sample_library.borrow_book("M1", "B1")
    sample_library.return_book("M1", "B1")
    book = sample_library._books["B1"]
    member = sample_library._members["M1"]
    assert book._available_copies == 2
    assert book not in member._borrowed_books

def test_borrow_invalid_book(sample_library):
    with pytest.raises(BookNotFoundError):
        sample_library.borrow_book("M1", "INVALID")

def test_borrow_invalid_member(sample_library):
    with pytest.raises(MemberNotFoundError):
        sample_library.borrow_book("INVALID", "B1")

def test_save_load_json(tmp_path):
    # Create temporary file path
    file_path = tmp_path / "library_test.json"
    lib = Library()
    lib.add_member(Member("M1", "Roshini"))
    lib.add_book(PhysicalBook("B1", "Python Basics", "Guido", 2))
    lib.save_to_file(file_path)
    
    # Load into new library
    new_lib = Library()
    new_lib.load_from_file(file_path)
    assert "M1" in new_lib._members
    assert "B1" in new_lib._books
