
import csv
import random
from datetime import date, timedelta

random.seed(42)

GENRES = ["Fiction", "Science", "History", "Computing", "Mathematics", "Biography", "Poetry"]
TITLE_START = ["The Silent", "Lost", "Hidden", "Modern", "Secret", "Golden",
               "Final", "Broken", "Ancient", "Endless"]
TITLE_END = ["River", "Garden", "Machine", "Empire", "Journey", "Code",
             "Mountain", "Star", "Letter", "Ocean"]
FIRST_NAMES = ["Asha", "Rahul", "Priya", "Arjun", "Meera", "Vikram", "Neha", "Rohan",
               "Kavya", "Aditya", "Sneha", "Karan", "Pooja", "Nikhil", "Ananya"]
LAST_NAMES = ["Sharma", "Verma", "Gupta", "Singh", "Iyer", "Reddy", "Das", "Patel",
              "Nair", "Mehta", "Ghosh", "Joshi"]

LOAN_DAYS = {"Student": 14, "Faculty": 30}
FINE_PER_DAY = {"Student": 1.0, "Faculty": 0.5}
END_OF_DATA = date(2026, 12, 31)


def make_books():
    titles = [f"{start} {end}" for start in TITLE_START for end in TITLE_END]
    random.shuffle(titles)
    books = []
    for index in range(60):
        author = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        genre = random.choice(GENRES)
        books.append({
            "book_id": f"B{index + 1:03d}",
            "title": titles[index],
            "author": author,
            "genre": genre,
            "year": random.randint(1995, 2025),
            "available": "True",
        })
    for index in (4, 17, 33):
        books[index]["genre"] = ""
    return books


def make_members():
    members = []
    for index in range(60):
        member_type = "Faculty" if index % 4 == 0 else "Student"
        members.append({
            "member_id": f"M{index + 1:03d}",
            "name": f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}",
            "member_type": member_type,
        })
    return members


def overlaps(busy_periods, start, end):
    return any(start <= old_end and old_start <= end for old_start, old_end in busy_periods)


def make_loans(books, members):
    member_type = {m["member_id"]: m["member_type"] for m in members}
    busy = {b["book_id"]: [] for b in books}
    loans = []

    while len(loans) < 80:
        member = random.choice(members)
        book = random.choice(books)
        start_day = date(2026, 1, 5) + timedelta(days=random.randint(0, 320))
        kind = member["member_type"]
        due = start_day + timedelta(days=LOAN_DAYS[kind])

        returned = random.random() < 0.85
        if returned:
            return_day = due + timedelta(days=random.randint(-6, 8))
            if return_day < start_day:
                return_day = start_day
            end = return_day
            late_days = max(0, (return_day - due).days)
            fine = f"{late_days * FINE_PER_DAY[kind]:.2f}"
            return_text = return_day.isoformat()
        else:
            end = END_OF_DATA
            fine = ""
            return_text = ""

        if overlaps(busy[book["book_id"]], start_day, end):
            continue
        busy[book["book_id"]].append((start_day, end))
        if not returned:
            book["available"] = "False"

        loans.append({
            "loan_id": str(len(loans) + 1),
            "member_id": member["member_id"],
            "book_id": book["book_id"],
            "issue_date": start_day.isoformat(),
            "due_date": due.isoformat(),
            "return_date": return_text,
            "fine": fine,
        })

    for row in random.sample(loans, 3):
        loans.append(dict(row))
    return loans


def write_csv(filename, rows, fieldnames):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    books = make_books()
    members = make_members()
    loans = make_loans(books, members)

    write_csv("books.csv", books,
              ["book_id", "title", "author", "genre", "year", "available"])
    write_csv("members.csv", members, ["member_id", "name", "member_type"])
    write_csv("loans.csv", loans,
              ["loan_id", "member_id", "book_id", "issue_date",
               "due_date", "return_date", "fine"])

    print(f"Created books.csv ({len(books)} rows)")
    print(f"Created members.csv ({len(members)} rows)")
    print(f"Created loans.csv ({len(loans)} rows)")


if __name__ == "__main__":
    main()
