# Library Management System with Usage Insights

A simple, menu-driven Python terminal application for managing books and members of a small library. It records book issues and returns (with fines) and analyses library usage with Pandas, NumPy and Matplotlib.

Course: Python Programming | University: K.R. Mangalam University | Faculty: Swati Jain

## Features

- View all books and search books by part of the title
- Issue and return books, with borrow limits, loan periods and fines
- Add new books and new members
- Count books by genre and total the fines collected (recursive function)
- Analyse usage: clean the data, group it, calculate statistics, draw 3 charts and write an insights file

## Borrowing Rules

| Rule                   | Student | Faculty |
|------------------------|---------|---------|
| Maximum books at once  | 2       | 5       |
| Loan period            | 14 days | 30 days |
| Fine per late day      | Rs. 1.00 | Rs. 0.50 |

## Project Files

| File                | Purpose                                                        |
|---------------------|----------------------------------------------------------------|
| main.py             | Menu-driven main program                                       |
| models.py           | Book, Member, StudentMember, FacultyMember, Library, custom exception and recursive sum_fines() |
| storage.py          | Loads and saves the CSV files                                  |
| analysis.py         | Pandas cleaning, NumPy statistics, Matplotlib charts, insights |
| generate_data.py    | Creates sample data (60 books, 60 members, 83 loan rows)       |
| requirements.txt    | Libraries needed to run the project                            |
| books.csv           | Book data                                                      |
| members.csv         | Member data                                                    |
| loans.csv           | Issue and return records                                       |
| charts/             | Charts created by the analysis                                 |
| insights.txt        | Summary of the analysis results                                |

## Setup

Requires Python 3.9 or newer.

1. Install the libraries:

   ```bash
   pip install -r requirements.txt
   ```

2. Create the sample data (run once):

   ```bash
   python generate_data.py
   ```

3. Start the program:

   ```bash
   python main.py
   ```

## Menu Guide

| Option | Action                                  |
|--------|-----------------------------------------|
| 1      | Show all books                          |
| 2      | Search book by title                    |
| 3      | Issue a book (Member ID and Book ID)    |
| 4      | Return a book (Loan ID)                 |
| 5      | Add a new book                          |
| 6      | Add a new member                        |
| 7      | Show genre count                        |
| 8      | Show total fines collected              |
| 9      | Run analysis (charts and insights.txt)  |
| 0      | Save and exit                           |

Data is saved after every change (options 3, 4, 5 and 6) and when you exit.

## Analysis Output

Option 9 cleans the data (removes duplicate loans, fills missing fines with 0 and missing genres with "Unknown"), then creates:

- `charts/genre_bar_chart.png` - loans by genre
- `charts/monthly_fines_line_chart.png` - fines by month
- `charts/member_type_pie_chart.png` - loans by member type
- `insights.txt` - a short written summary

## Concepts Used

Menu loop with if-elif and break, input validation with type casting, functions, lists, tuples, sets, dictionaries, a recursive function, list comprehensions, a frequency count, classes with encapsulation, inheritance with polymorphism, CSV file storage, a custom exception, Pandas, NumPy and Matplotlib.

## Limitations

- Data is stored in plain CSV files, with no database.
- Dates come from the computer clock.
- The lambda sort key and the generator are not included in this version.
- There is no automated unit-test file; the main rules were checked by hand.

## Contributions

| Team Member | Roll Number | Contribution |
|---|---|---|
| Namah Bhagat      | 2601730024  | Data storage and sample data: storage.py (CSV load and save) and generate_data.py (sample books, members and loans) |
| Ayush Ganguly     | 2601730072  | Core logic and menu: models.py (classes, inheritance, library rules, recursive fine total) and main.py (menu and input validation) |
| Ankur Tanwar      | 2601730040  | Data analysis: analysis.py (Pandas cleaning and grouping, NumPy statistics, three Matplotlib charts and insights file) |
| Paramjeet Yadav   | 2601730091  | Testing and documentation: testing all menu options and rules, README.md, the program flowchart and the project report PDF |
