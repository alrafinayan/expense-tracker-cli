"""Personal expense tracker with monthly summaries. Amounts in taka."""
import argparse
import json
import os
from collections import defaultdict
from datetime import date

DEFAULT_FILE = os.path.join(os.path.expanduser("~"), ".expenses.json")


def load(path=DEFAULT_FILE):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def save(expenses, path=DEFAULT_FILE):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(expenses, fh, indent=2, ensure_ascii=False)


def add_expense(expenses, amount, category, note="", on=None):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    entry = {"amount": amount, "category": category.strip().lower(),
             "note": note, "date": on or date.today().isoformat()}
    date.fromisoformat(entry["date"])
    expenses.append(entry)
    return entry


def monthly_summary(expenses, month):
    """Total per category for a month given as YYYY-MM."""
    totals = defaultdict(float)
    for entry in expenses:
        if entry["date"].startswith(month):
            totals[entry["category"]] += entry["amount"]
    return dict(sorted(totals.items(), key=lambda item: -item[1]))


def main():
    parser = argparse.ArgumentParser(description="Expense tracker (taka)")
    parser.add_argument("--file", default=DEFAULT_FILE)
    sub = parser.add_subparsers(dest="command", required=True)
    p_add = sub.add_parser("add")
    p_add.add_argument("amount", type=float)
    p_add.add_argument("category")
    p_add.add_argument("--note", default="")
    p_add.add_argument("--date", help="YYYY-MM-DD, defaults to today")
    p_sum = sub.add_parser("summary")
    p_sum.add_argument("--month", default=date.today().strftime("%Y-%m"), help="YYYY-MM")
    args = parser.parse_args()
    expenses = load(args.file)
    if args.command == "add":
        entry = add_expense(expenses, args.amount, args.category, args.note, args.date)
        save(expenses, args.file)
        print(f"Added {entry['amount']:.0f} Tk for {entry['category']}")
    else:
        summary = monthly_summary(expenses, args.month)
        for category, total in summary.items():
            print(f"{category:<15} {total:>10.0f} Tk")
        print(f"{'TOTAL':<15} {sum(summary.values()):>10.0f} Tk")


if __name__ == "__main__":
    main()
