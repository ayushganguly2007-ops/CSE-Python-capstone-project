
import csv
from models import Book, Library, StudentMember, FacultyMember

BOOKS_FILE = "books.csv"
MEMBERS_FILE = "members.csv"
LOANS_FILE = "loans.csv"

BOOK_FIELDS = ("book_id", "title", "author", "genre", "year", "available")
MEMBER_FIELDS = ("member_id", "name", "member_type")


def load_books(path=BOOKS_FILE):
    books = {}
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            book = Book(row["book_id"], row["title"], row["author"],
                        row["genre"], int(row["year"]),
                        available=(row["available"] == "True"))
            books[book.book_id] = book
    return books


def load_members(path=MEMBERS_FILE):
    members = {}
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["member_type"] == "Faculty":
                member = FacultyMember(row["member_id"], row["name"])
            else:
                member = StudentMember(row["member_id"], row["name"])
            members[member.member_id] = member
    return members


def load_loans(path=LOANS_FILE):
    loans = []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            loans.append(dict(row))
    return loans


def save_library(library):
    with open(BOOKS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=BOOK_FIELDS)
        writer.writeheader()
        for book in library.books.values():
            writer.writerow({
                "book_id": book.book_id, "title": book.title,
                "author": book.author, "genre": book.genre,
                "year": book.year, "available": book.available,
            })

    with open(MEMBERS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=MEMBER_FIELDS)
        writer.writeheader()
        for member in library.members.values():
            writer.writerow({
                "member_id": member.member_id, "name": member.name,
                "member_type": member.member_type(),
            })

    with open(LOANS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=Library.LOAN_FIELDS)
        writer.writeheader()
        writer.writerows(library.loans)


def load_library():
    try:
        return Library(load_books(), load_members(), load_loans())
    except FileNotFoundError:
        print("Data files not found. Run generate_data.py first, or start with empty data.")
        return Library({}, {}, [])
