
from datetime import date
from models import Book, StudentMember, FacultyMember, sum_fines
from storage import load_library, save_library
from analysis import run_analysis

MENU = (
    "1. Show all books",
    "2. Search book by title",
    "3. Issue a book",
    "4. Return a book",
    "5. Add a new book",
    "6. Add a new member",
    "7. Show genre count",
    "8. Show total fines collected",
    "9. Run analysis (charts + insights)",
    "0. Save and exit",
)


def get_int(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Please enter a whole number.")


def show_books(library):
    print(f"\n{'ID':<6}{'Title':<35}{'Genre':<14}{'Status'}")
    print("-" * 65)
    for book in library.books.values():
        status = "Available" if book.available else "Issued"
        print(f"{book.book_id:<6}{book.title[:33]:<35}{book.genre:<14}{status}")


def add_book(library):
    book_id = input("Book ID: ").strip()
    if book_id in library.books:
        print("This Book ID already exists.")
        return
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    genre = input("Genre: ").strip()
    year = get_int("Year of publication: ")
    library.books[book_id] = Book(book_id, title, author, genre, year)
    print(f"Book '{title}' added.")


def add_member(library):
    member_id = input("Member ID: ").strip()
    if member_id in library.members:
        print("This Member ID already exists.")
        return
    name = input("Name: ").strip()
    print("1. Student   2. Faculty")
    choice = get_int("Choose member type: ")
    if choice == 2:
        library.members[member_id] = FacultyMember(member_id, name)
    else:
        library.members[member_id] = StudentMember(member_id, name)
    print(f"Member '{name}' added.")


def main():
    library = load_library()
    print("\n=== Library Management System ===")

    while True:
        print()
        for line in MENU:
            print(line)
        choice = get_int("Enter your choice: ")

        if choice == 1:
            show_books(library)

        elif choice == 2:
            keyword = input("Enter part of the title: ")
            results = library.search_books(keyword)
            if not results:
                print("No books found.")
            for book in results:
                print(f"{book.book_id} - {book.title} by {book.author} "
                      f"({'Available' if book.available else 'Issued'})")

        elif choice == 3:
            member_id = input("Member ID: ").strip()
            book_id = input("Book ID: ").strip()
            ok, message = library.issue_book(member_id, book_id, date.today())
            print(message)

        elif choice == 4:
            loan_id = input("Loan ID: ").strip()
            ok, message = library.return_book(loan_id, date.today())
            print(message)

        elif choice == 5:
            add_book(library)

        elif choice == 6:
            add_member(library)

        elif choice == 7:
            for genre, count in library.genre_frequency().items():
                print(f"{genre or '(no genre)':<15} {count}")
            print("Different genres:", sorted(library.unique_genres()))

        elif choice == 8:
            total = sum_fines(library.loans)
            print(f"Total fines collected so far: Rs. {total:.2f}")

        elif choice == 9:
            save_library(library)
            run_analysis()

        elif choice == 0:
            save_library(library)
            print("Data saved. Goodbye!")
            break

        else:
            print("Please choose a number from the menu.")

        if choice in (3, 4, 5, 6):
            save_library(library)
            print("(Saved)")


if __name__ == "__main__":
    main()
