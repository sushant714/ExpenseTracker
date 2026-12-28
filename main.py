
import argparse
from datetime import datetime

import db


# ------------------------------------------------
# EXPENSE TRACKER CLASS
# ------------------------------------------------

class ExpenseTracker:

    def __init__(self):

        # Create database table automatically
        db.create_table()

    # --------------------------------------------
    # ADD EXPENSE
    # --------------------------------------------

    def add(self, date, category, amount, description):

        try:

            datetime.strptime(date, "%Y-%m-%d")

            amount = float(amount)

            if amount < 0:
                raise ValueError("Amount cannot be negative.")

            if not category.strip():
                raise ValueError("Category cannot be empty.")

            db.add_expense(
                date,
                category.strip(),
                amount,
                description
            )

        except ValueError as error:

            print("Invalid Input:", error)

    # --------------------------------------------
    # SHOW ALL EXPENSES
    # --------------------------------------------

    def show_expenses(self):

        expenses = db.get_all()

        if not expenses:

            print("No expenses found.")

            return

        print("\n========== ALL EXPENSES ==========")

        for expense in expenses:

            expense_id, date, category, amount, description = expense

            print(
                f"ID: {expense_id} | "
                f"Date: {date} | "
                f"Category: {category} | "
                f"Amount: Rs.{amount:.2f} | "
                f"Description: {description}"
            )

    # --------------------------------------------
    # SUMMARY
    # --------------------------------------------

    def summary(self, month=None):

        if month:

            try:

                datetime.strptime(month, "%Y-%m")

            except ValueError:

                print("Invalid month. Use YYYY-MM format.")

                return

        totals = db.get_totals_by_category(month)

        if not totals:

            print("No expenses found for this period.")

            return

        print("\n========== EXPENSE SUMMARY ==========")

        if month:

            print("Month:", month)

        else:

            print("Month: All time")

        grand_total = 0

        for category, total in totals:

            print(f"{category}: Rs.{total:.2f}")

            grand_total += total

        print("-------------------------------------")

        print(f"Grand Total: Rs.{grand_total:.2f}")


# ------------------------------------------------
# COMMAND LINE ARGUMENTS
# ------------------------------------------------

def main():

    parser = argparse.ArgumentParser(
        description="Python SQLite Expense Tracker"
    )

    # Create subcommands
    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # --------------------------------------------
    # IMPORT COMMAND
    # --------------------------------------------

    import_parser = subparsers.add_parser(
        "import",
        help="Import CSV data into SQLite"
    )

    import_parser.add_argument(
        "path",
        help="Path of CSV file"
    )

    # --------------------------------------------
    # SUMMARY COMMAND
    # --------------------------------------------

    summary_parser = subparsers.add_parser(
        "summary",
        help="Show expense summary"
    )

    summary_parser.add_argument(
        "--month",
        help="Filter expenses by month (YYYY-MM)"
    )

    # --------------------------------------------
    # ADD COMMAND
    # --------------------------------------------

    add_parser = subparsers.add_parser(
        "add",
        help="Add a new expense"
    )

    add_parser.add_argument(
        "--date",
        required=True,
        help="Expense date (YYYY-MM-DD)"
    )

    add_parser.add_argument(
        "--category",
        required=True,
        help="Expense category"
    )

    add_parser.add_argument(
        "--amount",
        required=True,
        type=float,
        help="Expense amount"
    )

    add_parser.add_argument(
        "--description",
        default="",
        help="Expense description"
    )

    # --------------------------------------------
    # LIST COMMAND
    # --------------------------------------------

    subparsers.add_parser(
        "list",
        help="Display all expenses"
    )

    # Parse arguments
    args = parser.parse_args()

    # Create ExpenseTracker object
    tracker = ExpenseTracker()

    # --------------------------------------------
    # EXECUTE COMMANDS
    # --------------------------------------------

    if args.command == "import":

        db.import_csv(args.path)

    elif args.command == "summary":

        tracker.summary(args.month)

    elif args.command == "add":

        tracker.add(
            args.date,
            args.category,
            args.amount,
            args.description
        )

    elif args.command == "list":

        tracker.show_expenses()


# ------------------------------------------------
# PROGRAM ENTRY POINT
# ------------------------------------------------

if __name__ == "__main__":

    main()
