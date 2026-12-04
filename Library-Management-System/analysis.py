
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CHARTS_FOLDER = "charts"
INSIGHTS_FILE = "insights.txt"


def load_data():
    books = pd.read_csv("books.csv")
    members = pd.read_csv("members.csv")
    loans = pd.read_csv("loans.csv")
    return books, members, loans


def clean_data(books, members, loans):
    print("\nMissing values before cleaning:")
    print("  books genre :", books["genre"].isna().sum())
    print("  loans fine  :", loans["fine"].isna().sum(), "(active loans have no fine yet)")

    print("Duplicate loan rows before cleaning:", loans.duplicated().sum())

    loans = loans.drop_duplicates()
    loans["fine"] = loans["fine"].fillna(0.0)
    books["genre"] = books["genre"].fillna("Unknown")
    return books, members, loans


def build_table(books, members, loans):
    table = loans.merge(books[["book_id", "genre"]], on="book_id", how="left")
    table = table.merge(members[["member_id", "member_type"]], on="member_id", how="left")
    table["issue_date"] = pd.to_datetime(table["issue_date"])
    return table


def run_analysis():
    books, members, loans = load_data()
    books, members, loans = clean_data(books, members, loans)
    table = build_table(books, members, loans)
    os.makedirs(CHARTS_FOLDER, exist_ok=True)

    insights = []

    returned = table[table["return_date"].notna()]
    overdue = returned[returned["fine"] > 0]

    genre_counts = table.groupby("genre").size().sort_values(ascending=False)
    top_genre = genre_counts.index[0]
    insights.append(f"Most borrowed genre: {top_genre} ({genre_counts.iloc[0]} loans).")

    monthly_fines = table.groupby(table["issue_date"].dt.to_period("M"))["fine"].sum()
    insights.append(f"Total fines collected: Rs. {table['fine'].sum():.2f}.")

    if len(overdue) > 0:
        fines = overdue["fine"].to_numpy(dtype=float)
        insights.append(f"Overdue loans: {len(overdue)} out of {len(returned)} returned loans.")
        insights.append(f"Average fine per overdue loan: Rs. {np.mean(fines):.2f} "
                        f"(std dev Rs. {np.std(fines):.2f}).")
    else:
        insights.append("No overdue loans were found.")

    loan_counts = table.groupby("member_type").size()
    insights.append("Loans by member type: " +
                    ", ".join(f"{name}={count}" for name, count in loan_counts.items()) + ".")

    plt.figure(figsize=(8, 4))
    genre_counts.plot(kind="bar", color="steelblue")
    plt.title("Most Borrowed Genres")
    plt.xlabel("Genre")
    plt.ylabel("Number of loans")
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_FOLDER, "genre_bar_chart.png"))
    plt.close()

    plt.figure(figsize=(8, 4))
    months = [str(period) for period in monthly_fines.index]
    plt.plot(months, monthly_fines.values, marker="o", color="darkorange")
    plt.title("Fine Collection by Month")
    plt.xlabel("Month")
    plt.ylabel("Fine (Rs.)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_FOLDER, "monthly_fines_line_chart.png"))
    plt.close()

    plt.figure(figsize=(5, 5))
    plt.pie(loan_counts.values, labels=loan_counts.index, autopct="%1.1f%%")
    plt.title("Loans by Member Type")
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_FOLDER, "member_type_pie_chart.png"))
    plt.close()

    with open(INSIGHTS_FILE, "w", encoding="utf-8") as file:
        file.write("LIBRARY USAGE INSIGHTS\n")
        file.write("=" * 30 + "\n")
        for line in insights:
            file.write("- " + line + "\n")

    print("\nAnalysis complete.")
    print(f"Charts saved in the '{CHARTS_FOLDER}' folder (3 charts).")
    print(f"Insights saved to '{INSIGHTS_FILE}':")
    for line in insights:
        print("  -", line)
