# Command-Line Expense Tracker

A terminal program that records daily expenses, saves them to a CSV file and prints a monthly summary.

## Features
- Add an expense with date, category, amount and note
- Rejects empty, negative, zero and non-numeric amounts, and invalid dates
- Keeps data in `expenses.csv` after the program restarts
- Monthly summary: total spent, total per category and largest expense

## Requirements
Python 3.8 or newer. No extra libraries.

## How to run
```
python expense_tracker.py
```
On macOS or Linux, use `python3`.

## Example: adding an expense
```
Choose (1-3): 1
Date (YYYY-MM-DD, Enter for today): 2026-12-14
Category: food
Amount: -50
Error: Amount must be greater than zero.
Amount: 60
Note (optional): Tea
Expense saved.
```

## Example: monthly summary (using the sample data)
```
Choose (1-3): 2
Month (YYYY-MM, Enter for this month): 2026-12

Summary for 2026-12
--------------------------------
Total spent: Rs. 910.50

By category:
  Books           Rs.     450.00
  Food            Rs.     340.50
  Travel          Rs.     120.00

Largest expense:
  2026-12-08 | Books | Rs. 450.00 | Python book
```

## Files
| File | Purpose |
|---|---|
| `expense_tracker.py` | The program |
| `expenses.csv` | Sample data |
| `README.md` | Documentation |
