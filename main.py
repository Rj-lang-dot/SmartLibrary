"""
main.py

Console-based interface for the Smart Library System.
Allows adding books, members, borrowing, returning, saving, and loading.
"""

from library.library import Library
from library.book import PhysicalBook, EBook
from library.member import Member
from library.exceptions import (
    BookNotFoundError,
    MemberNotFoundError,
    BookNotAvailableError
)

def show_menu():
    """Display the main menu options."""
    print("\n==== SMART LIBRARY MENU ====")
    print("1. Add Physical Book")
    print("2. Add EBook")
    print("3. Add Member")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Save Library")
    print("7. Load Library")
    print("0. Exit")

def main():
    """Main function to run the Smart Library console interface."""
    library = Library()

    while True:
        show_menu()
        choice = input("Enter choice: ")

        try:
            if choice == "1":
                book_id = input("Book ID: ")
                title = input("Title: ")
                author = input("Author: ")
                copies = int(input("Available copies: "))
                library.add_book(PhysicalBook(book_id, title, author, copies))
                print("Physical book added")

            elif choice == "2":
                book_id = input("Book ID: ")
                title = input("Title: ")
                author = input("Author: ")
                size = float(input("File size (MB): "))
                library.add_book(EBook(book_id, title, author, size))
                print("EBook added")

            elif choice == "3":
                member_id = input("Member ID: ")
                name = input("Member name: ")
                library.add_member(Member(member_id, name))
                print("Member added")

            elif choice == "4":
                member_id = input("Member ID: ")
                book_id = input("Book ID: ")
                library.borrow_book(member_id, book_id)
                print("Book borrowed")

            elif choice == "5":
                member_id = input("Member ID: ")
                book_id = input("Book ID: ")
                library.return_book(member_id, book_id)
                print("Book returned")

            elif choice == "6":
                library.save_to_file("library_data.json")
                print("Library saved")

            elif choice == "7":
                library.load_from_file("library_data.json")
                print("Library loaded")

            elif choice == "0":
                print("Goodbye 👋")
                break

            else:
                print("Invalid choice")

        except (BookNotFoundError, MemberNotFoundError, BookNotAvailableError) as e:
            print("Error:", e)
        except ValueError:
            print("Invalid input type")

if __name__ == "__main__":
    main()
