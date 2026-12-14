"""Command-line expense tracker that stores data in a CSV file."""

import csv
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "amount", "note"]


def parse_date(text):
    """Return a date in YYYY-MM-DD form. Empty input means today."""
    text = text.strip()
    if not text:
        return date.today().isoformat()
    try:
        return datetime.strptime(text, "%Y-%m-%d").date().isoformat()
    except ValueError:
        raise ValueError("Date must be a real date in YYYY-MM-DD format.")


def parse_amount(text):
    """Return a positive amount, or raise ValueError with a clear message."""
    text = text.strip()
    if not text:
        raise ValueError("Amount cannot be empty.")
    try:
        amount = Decimal(text)
    except InvalidOperation:
        raise ValueError("Amount must be a number, for example 250 or 99.50.")
    if not amount.is_finite():
        raise ValueError("Amount must be a normal number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    if amount > 1_000_000_000:
        raise ValueError("Amount is too large.")
    if amount != round(amount, 2):
        raise ValueError("Amount can have at most 2 decimal places.")
    return amount


def parse_category(text):
    """Return a tidy category name, so 'food' and 'FOOD' are grouped."""
    text = text.strip()
    if not text:
        raise ValueError("Category cannot be empty.")
    return text.title()


def load_expenses():
    """Read all valid expenses from the CSV file."""
    if not DATA_FILE.exists():
        return []
    expenses = []
    with DATA_FILE.open(newline="", encoding="utf-8-sig") as file:
        for line_number, row in enumerate(csv.DictReader(file), start=2):
            try:
                expenses.append({
                    "date": parse_date(row["date"] or ""),
                    "category": parse_category(row["category"] or ""),
                    "amount": parse_amount(row["amount"] or ""),
                    "note": row["note"] or "",
                })
            except (KeyError, ValueError) as error:
                print(f"Warning: skipped line {line_number}: {error}")
    return expenses


def save_expense(expense):
    """Append one expense to the CSV file."""
    is_new = not DATA_FILE.exists() or DATA_FILE.stat().st_size == 0
    # A hand-edited file may not end with a newline.
    needs_newline = not is_new and not DATA_FILE.read_bytes().endswith(b"\n")
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        if needs_newline:
            file.write("\n")
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow(expense)


def ask(prompt, parser):
    """Keep asking until the parser accepts the input."""
    while True:
        try:
            return parser(input(prompt))
        except ValueError as error:
            print(f"Error: {error}")


def add_expense():
    expense = {
        "date": ask("Date (YYYY-MM-DD, Enter for today): ", parse_date),
        "category": ask("Category: ", parse_category),
        "amount": ask("Amount: ", parse_amount),
        "note": input("Note (optional): ").strip(),
    }
    try:
        save_expense(expense)
    except OSError as error:
        print(f"Error: could not save the expense ({error}).")
        return
    print("Expense saved.")


def parse_month(text):
    """Return a month in YYYY-MM form. Empty input means this month."""
    text = text.strip()
    if not text:
        return date.today().strftime("%Y-%m")
    try:
        return datetime.strptime(text, "%Y-%m").strftime("%Y-%m")
    except ValueError:
        raise ValueError("Month must be in YYYY-MM format.")


def monthly_summary():
    month = ask("Month (YYYY-MM, Enter for this month): ", parse_month)
    expenses = [e for e in load_expenses() if e["date"].startswith(month)]
    if not expenses:
        print(f"No expenses found for {month}.")
        return

    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    largest = max(expenses, key=lambda e: e["amount"])

    print(f"\nSummary for {month}")
    print("-" * 32)
    print(f"Total spent: Rs. {sum(totals.values()):.2f}")
    print("\nBy category:")
    for category, total in sorted(totals.items(), key=lambda item: -item[1]):
        print(f"  {category:<15} Rs. {total:>10.2f}")
    print("\nLargest expense:")
    print(f"  {largest['date']} | {largest['category']} | "
          f"Rs. {largest['amount']:.2f} | {largest['note']}")


def main():
    actions = {"1": add_expense, "2": monthly_summary}
    try:
        while True:
            print("\n=== Expense Tracker ===")
            print("1. Add expense\n2. Monthly summary\n3. Exit")
            choice = input("Choose (1-3): ").strip()
            if choice == "3":
                break
            if choice in actions:
                actions[choice]()
            else:
                print("Error: please enter 1, 2 or 3.")
    except (KeyboardInterrupt, EOFError):
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()
