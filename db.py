
import sqlite3
import csv
import hashlib
from pathlib import Path


# Database file
DB_NAME = "expenses.db"


# Required CSV columns
REQUIRED_COLUMNS = {
    "date",
    "category",
    "amount"
}


# ------------------------------------------------
# 1. DATABASE CONNECTION
# ------------------------------------------------

def get_connection():

    conn = sqlite3.connect(DB_NAME)

    return conn


# ------------------------------------------------
# 2. CREATE EXPENSES TABLE
# ------------------------------------------------

def create_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            date TEXT NOT NULL,

            category TEXT NOT NULL,

            amount REAL NOT NULL,

            description TEXT,

            import_hash TEXT UNIQUE
        )
    """)

    conn.commit()

    conn.close()


# ------------------------------------------------
# 3. ADD EXPENSE
# ------------------------------------------------

def add_expense(date, category, amount, description=""):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        cursor.execute("""
            INSERT INTO expenses
            (date, category, amount, description)

            VALUES (?, ?, ?, ?)
        """, (date, category, amount, description))

        conn.commit()

        print("Expense added successfully!")

    except sqlite3.Error as error:

        print("Database Error:", error)

    finally:

        conn.close()


# ------------------------------------------------
# 4. GET ALL EXPENSES
# ------------------------------------------------

def get_all():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, date, category, amount, description
        FROM expenses
        ORDER BY date
    """)

    expenses = cursor.fetchall()

    conn.close()

    return expenses


# ------------------------------------------------
# 5. GET TOTALS BY CATEGORY
# ------------------------------------------------

def get_totals_by_category(month=None):

    conn = get_connection()

    cursor = conn.cursor()

    if month:

        cursor.execute("""
            SELECT category, SUM(amount)

            FROM expenses

            WHERE date LIKE ?

            GROUP BY category
        """, (month + "%",))

    else:

        cursor.execute("""
            SELECT category, SUM(amount)

            FROM expenses

            GROUP BY category
        """)

    totals = cursor.fetchall()

    conn.close()

    return totals


# ------------------------------------------------
# 6. IMPORT CSV INTO SQLITE
# ------------------------------------------------

def import_csv(path):

    file_path = Path(path)

    # Check file existence
    if not file_path.is_file():

        print("Error: CSV file does not exist.")

        return

    conn = get_connection()

    cursor = conn.cursor()

    imported = 0
    skipped = 0

    try:

        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

            reader = csv.DictReader(file)

            # Validate CSV columns
            if not reader.fieldnames:

                raise ValueError("CSV file has no header.")

            columns = set(reader.fieldnames)

            missing = REQUIRED_COLUMNS - columns

            if missing:

                raise ValueError(
                    f"Missing CSV columns: {', '.join(sorted(missing))}"
                )

            for row_number, row in enumerate(reader, start=2):

                try:

                    date = row["date"].strip()

                    category = row["category"].strip()

                    amount = float(row["amount"])

                    description = (
                        row.get("description") or ""
                    ).strip()

                    # Basic validation
                    if not date or not category:

                        raise ValueError(
                            "Date and category cannot be empty."
                        )

                    if amount < 0:

                        raise ValueError(
                            "Amount cannot be negative."
                        )

                    # Generate unique fingerprint
                    record = (
                        date,
                        category,
                        amount,
                        description
                    )

                    fingerprint = hashlib.sha256(
                        repr(record).encode("utf-8")
                    ).hexdigest()

                    cursor.execute("""
                        INSERT OR IGNORE INTO expenses

                        (date, category, amount, description, import_hash)

                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        date,
                        category,
                        amount,
                        description,
                        fingerprint
                    ))

                    if cursor.rowcount == 1:

                        imported += 1

                    else:

                        skipped += 1

                except (ValueError, TypeError, KeyError) as error:

                    print(
                        f"Row {row_number} skipped: {error}"
                    )

        conn.commit()

        print("\nCSV Import Completed!")

        print("Imported:", imported)

        print("Duplicates skipped:", skipped)

    except (OSError, UnicodeError, csv.Error, ValueError) as error:

        conn.rollback()

        print("Import Error:", error)

    finally:

        conn.close()
