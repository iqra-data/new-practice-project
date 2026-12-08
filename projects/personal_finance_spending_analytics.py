"""Tiny CLI expense tracker using the Python standard library."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path


def add_expense(path: Path, category: str, amount: str) -> None:
    try:
        value = Decimal(amount)
    except InvalidOperation as exc:
        raise ValueError("Amount must be a number") from exc
    if not value.is_finite() or value <= 0:
        raise ValueError("Amount must be positive and finite")
    path.parent.mkdir(parents=True, exist_ok=True)
    new_file = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if new_file:
            writer.writerow(["category", "amount"])
        writer.writerow([category, str(value)])


def totals(path: Path) -> dict[str, Decimal]:
    result = defaultdict(lambda: Decimal("0"))
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            result[record["category"]] += Decimal(record["amount"])
    return dict(result)


def main() -> None:
    parser = argparse.ArgumentParser(description="Personal CSV expense tracker")
    parser.add_argument("--file", type=Path, default=Path("expenses.csv"))
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("category")
    add.add_argument("amount")
    sub.add_parser("summary")
    args = parser.parse_args()
    if args.command == "add":
        add_expense(args.file, args.category, args.amount)
        print("Saved")
    else:
        for category, amount in sorted(totals(args.file).items()):
            print(f"{category}: {amount:.2f}")


if __name__ == "__main__":
    main()
