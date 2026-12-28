# Python Expense Tracker – SQLite Database

## 📌 Project Overview

This project is a Python-based Expense Tracker that stores and manages expense records using an SQLite database.

It is an upgraded version of my Week 2 CSV Expense Tracker project. Instead of managing expenses only through CSV files, this version uses SQLite for persistent data storage and SQL queries for data analysis.

## 🚀 Features

- SQLite database integration.
- Automatic database and table creation.
- Add new expenses.
- Display all expense records.
- Import expense data from CSV files.
- Duplicate CSV import prevention.
- Calculate total expenses by category.
- Filter expense summaries by month.
- Command-line interface using argparse.
- Error handling for invalid inputs and missing files.

## 🛠️ Technologies Used

- Python 3
- SQLite3
- CSV Module
- Argparse
- Hashlib
- VS Code
- Git & GitHub

## 📂 Project Structure

```text
ExpenseTracker/
│
├── data/
│   └── expenses.csv
│
├── db.py
├── main.py
├── expenses.db
└── README.md
```

## 💻 How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open project folder

```bash
cd ExpenseTracker
```

### 3. Import CSV data

```bash
python main.py import data/expenses.csv
```

### 4. Display all expenses

```bash
python main.py list
```

### 5. Show expense summary

```bash
python main.py summary
```

### 6. Filter expenses by month

```bash
python main.py summary --month 2025-03
```

### 7. Add a new expense

```bash
python main.py add --date 2025-04-10 --category Food --amount 250 --description "Dinner"
```

### 8. View help

```bash
python main.py --help
```

## 📊 SQL Concepts Practiced

- CREATE TABLE
- INSERT INTO
- SELECT
- WHERE
- GROUP BY
- SUM()
- SQL parameterized queries

## 🎯 Learning Outcomes

Through this project, I learned:

- How to connect Python with SQLite.
- How to create and manage database tables.
- How to perform CRUD-related database operations.
- How to import CSV data into a database.
- How to write SQL queries for expense analysis.
- How to build command-line applications using argparse.
- How to handle errors in Python applications.

## 📅 Internship Progress

**Week 3 – SQLite Database Integration**

This project was developed as part of my Python Developer Internship learning journey.

## 👨‍💻 Author

**Sushant Kumar**

GitHub: https://github.com/sushant714

---

⭐ Thank you for visiting my project!  
Feel free to explore and provide feedback.
