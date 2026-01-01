import csv
import json
import os
from datetime import datetime

DATA_DIR = "data"
CSV_PATH = os.path.join(DATA_DIR, "expenses.csv")
JSON_PATH = os.path.join(DATA_DIR, "expenses.json")
DATE_FORMAT = "%Y-%m-%d"


def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)


def load_expenses():
    if os.path.exists(JSON_PATH):
        with open(JSON_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    ensure_data_dir()
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "amount", "category", "note"])
        for exp in expenses:
            writer.writerow([exp["date"], exp["amount"], exp["category"], exp["note"]])


def add_expense(expenses):
    date_str = input("Date (YYYY-MM-DD): ").strip()
    if not is_valid_date(date_str):
        print("Invalid date format.")
        return

    amount_str = input("Amount: ").strip()
    try:
        amount = float(amount_str)
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("Amount must be a number.")
        return

    category = input("Category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    note = input("Note (optional): ").strip()

    expenses.append({
        "date": date_str,
        "amount": round(amount, 2),
        "category": category,
        "note": note,
    })
    save_expenses(expenses)
    print("Expense saved.")


def show_monthly_summary(expenses):
    month = input("Month (YYYY-MM): ").strip()
    if not is_valid_month(month):
        print("Invalid month format.")
        return

    total = 0.0
    for exp in expenses:
        if exp["date"].startswith(month):
            total += exp["amount"]

    print(f"Total for {month}: {total:.2f}")


def show_category_report(expenses):
    month = input("Month (YYYY-MM): ").strip()
    if not is_valid_month(month):
        print("Invalid month format.")
        return

    category_totals = {}
    for exp in expenses:
        if exp["date"].startswith(month):
            category = exp["category"]
            category_totals[category] = category_totals.get(category, 0) + exp["amount"]

    if not category_totals:
        print("No expenses for that month.")
        return

    print(f"Category report for {month}:")
    for category, total in sorted(category_totals.items()):
        print(f"- {category}: {total:.2f}")


def list_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n--- All Expenses ---")
    for exp in expenses:
        print(f"{exp['date']} | {exp['amount']:.2f} | {exp['category']} | {exp['note']}")


def is_valid_date(date_str):
    try:
        datetime.strptime(date_str, DATE_FORMAT)
        return True
    except ValueError:
        return False


def is_valid_month(month_str):
    if len(month_str) != 7 or month_str[4] != "-":
        return False
    try:
        datetime.strptime(month_str + "-01", DATE_FORMAT)
        return True
    except ValueError:
        return False


def main():
    expenses = load_expenses()

    while True:
        print("\n=== Expense Insight ===")
        print("1. Add expense")
        print("2. List expenses")
        print("3. Monthly total")
        print("4. Category report")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_monthly_summary(expenses)
        elif choice == "4":
            show_category_report(expenses)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
