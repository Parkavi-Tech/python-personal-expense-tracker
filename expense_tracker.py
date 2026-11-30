import sqlite3

con = sqlite3.connect("expenses.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY,
    name TEXT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")
con.commit()

while True:
    print("\n--- PERSONAL EXPENSE TRACKER ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search by Category")
    print("4. Total Expenses")
    print("5. Monthly Expenses")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        date = input("Enter date (YYYY-MM-DD): ")

        cur.execute(
            "INSERT INTO expenses (name, amount, category, date) VALUES (?, ?, ?, ?)",
            (name, amount, category, date)
        )
        con.commit()
        print("Expense added successfully!")

    elif choice == "2":
        cur.execute("SELECT * FROM expenses")
        for expense in cur.fetchall():
            print(expense)

    elif choice == "3":
        category = input("Enter category: ")
        cur.execute("SELECT * FROM expenses WHERE category LIKE ?",
                    ('%' + category + '%',))
        results = cur.fetchall()

        for expense in results:
            print(expense)

        if not results:
            print("No expenses found.")

    elif choice == "4":
        cur.execute("SELECT SUM(amount) FROM expenses")
        total = cur.fetchone()[0]
        print("Total Expenses:", total if total else 0)

    elif choice == "5":
        month = input("Enter month (YYYY-MM): ")
        cur.execute("SELECT SUM(amount) FROM expenses WHERE date LIKE ?",
                    (month + '%',))
        total = cur.fetchone()[0]
        print("Monthly Expenses:", total if total else 0)

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

con.close()
