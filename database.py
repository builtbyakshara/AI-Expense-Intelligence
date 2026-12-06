
import sqlite3


def create_table():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        item TEXT,
        amount REAL,
        category TEXT
    )
    """)

    connection.commit()
    connection.close()


def show_expenses():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    connection.close()
    return expenses


def add_expense(item, amount, category):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO expenses(item, amount, category) VALUES(?, ?, ?)",
        (item, amount, category)
    )
    new_id= cursor.lastrowid

    connection.commit()
    connection.close()
    return new_id

def show_total():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    result = cursor.fetchone()

    connection.close()
    return result[0]


def show_category_totals():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    results = cursor.fetchall()

    connection.close()
    return results


def show_category_expenses(category):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses WHERE category = ? COLLATE NOCASE", (category,))
    results = cursor.fetchall()

    connection.close()
    return results

def show_amount_expenses(amount):
    connection= sqlite3.connect("expenses.db")
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM expenses WHERE amount>=?",(amount,))
    result= cursor.fetchall()
    connection.close()
    return result

def show_filter_expenses(min_amount, category):
    connection= sqlite3.connect("expenses.db")
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM expenses WHERE amount>=? AND category=? COLLATE NOCASE",(min_amount,category,))
    result= cursor.fetchall()
    connection.close()
    return result

def get_expense_by_id(expense_id):
    connection=sqlite3.connect("expenses.db")
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM expenses WHERE id=?",(expense_id,))
    result=cursor.fetchone()
    connection.close()
    return result

def delete_expense(expense_id):
    connection=sqlite3.connect("expenses.db")
    cursor=connection.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,)) 
    connection.commit()
    connection.close()

if __name__ == "__main__":
    create_table()

    print("All expenses:", show_expenses())
    print("Total expenses:", show_total())
    print("Category totals:", show_category_totals())
