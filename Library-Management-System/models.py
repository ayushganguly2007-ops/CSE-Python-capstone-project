
from datetime import date, timedelta


class BookNotAvailableError(Exception):
    pass


class Book:
    def __init__(self, book_id, title, author, genre, year, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.__available = available

    @property
    def available(self):
        return self.__available

    def issue(self):
        if not self.__available:
            raise BookNotAvailableError(f"'{self.title}' is already issued.")
        self.__available = False

    def return_book(self):
        self.__available = True


class Member:

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name

    def member_type(self):
        return "Member"

    def borrow_limit(self):
        return 2

    def loan_days(self):
        return 14

    def fine_per_day(self):
        return 1.0


class StudentMember(Member):
    def member_type(self):
        return "Student"

    def borrow_limit(self):
        return 2

    def loan_days(self):
        return 14

    def fine_per_day(self):
        return 1.0


class FacultyMember(Member):
    def member_type(self):
        return "Faculty"

    def borrow_limit(self):
        return 5

    def loan_days(self):
        return 30

    def fine_per_day(self):
        return 0.5


def sum_fines(loans, index=0):
    if index >= len(loans):
        return 0.0
    fine_text = loans[index]["fine"]
    fine = float(fine_text) if fine_text else 0.0
    return fine + sum_fines(loans, index + 1)


class Library:
    LOAN_FIELDS = ("loan_id", "member_id", "book_id", "issue_date",
                   "due_date", "return_date", "fine")

    def __init__(self, books, members, loans):
        self.books = books
        self.members = members
        self.loans = loans

    def next_loan_id(self):
        if not self.loans:
            return 1
        return max(int(loan["loan_id"]) for loan in self.loans) + 1

    def find_active_loan(self, loan_id):
        matches = [loan for loan in self.loans
                   if loan["loan_id"] == loan_id and loan["return_date"] == ""]
        return matches[0] if matches else None

    def active_loan_count(self, member_id):
        return len([loan for loan in self.loans
                    if loan["member_id"] == member_id and loan["return_date"] == ""])

    def search_books(self, keyword):
        keyword = keyword.lower()
        return [book for book in self.books.values()
                if keyword in book.title.lower()]

    def issue_book(self, member_id, book_id, today):
        if member_id not in self.members:
            return False, "Member ID not found."
        if book_id not in self.books:
            return False, "Book ID not found."

        member = self.members[member_id]
        if self.active_loan_count(member_id) >= member.borrow_limit():
            return False, f"Borrow limit reached ({member.borrow_limit()} books)."

        book = self.books[book_id]
        try:
            book.issue()
        except BookNotAvailableError as error:
            return False, str(error)

        due = today + timedelta(days=member.loan_days())
        self.loans.append({
            "loan_id": str(self.next_loan_id()),
            "member_id": member_id,
            "book_id": book_id,
            "issue_date": today.isoformat(),
            "due_date": due.isoformat(),
            "return_date": "",
            "fine": "",
        })
        return True, f"Issued '{book.title}' to {member.name}. Due on {due}."

    def return_book(self, loan_id, today):
        loan = self.find_active_loan(loan_id)
        if loan is None:
            return False, "No active loan found with that Loan ID."

        member = self.members[loan["member_id"]]
        due = date.fromisoformat(loan["due_date"])
        late_days = max(0, (today - due).days)
        fine = late_days * member.fine_per_day()

        loan["return_date"] = today.isoformat()
        loan["fine"] = f"{fine:.2f}"
        self.books[loan["book_id"]].return_book()
        return True, f"Book returned. Late days: {late_days}. Fine: Rs. {fine:.2f}"

    def genre_frequency(self):
        counts = {}
        for book in self.books.values():
            counts[book.genre] = counts.get(book.genre, 0) + 1
        return counts

    def unique_genres(self):
        return {book.genre for book in self.books.values()}
