import json
import sqlite3


def load_expenses(file_path="expenses.json"):
    try:
        with open(file_path, "r", encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses(expense_list, file_path="expenses.json"):
    with open(file_path, 'w', encoding="utf-8") as file:
        json.dump(expense_list, file, ensure_ascii=False, indent=4)


def checking_for_an_empty_table():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM expenses")
    if cursor.fetchone()[0] == 0:
        raise ValueError("В таблице ничего нет, добавьте какой-то расход")


def crete_table_expenses(file_path="expenses.db"):
    conntext = sqlite3.connect(file_path)
    cursor = conntext.cursor()
    cursor.execute(
        '''CREATE TABLE IF NOT EXISTS expenses
        (id INTEGER PRIMARY KEY, category TEXT, amount INTEGER)''')


def select_sql(file_path="expenses.db"):
    connection = sqlite3.connect(file_path)
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM expenses")
    return cursor.fetchall()


def insert_sql(category, amount, file_path="expenses.db"):
    connection = sqlite3.connect(file_path)
    cursor = connection.cursor()
    if amount > 0:
        cursor.execute("INSERT INTO expenses (category, amount) VALUES (?, ?)", (category, amount))
        connection.commit()
        connection.close()
    elif amount <= 0:
        connection.close()
        raise ValueError("Значение меньше или ровно 0")


def select_sql_category(file_path="expenses.db"):
    connection = sqlite3.connect(file_path)
    cursor = connection.cursor()
    cursor.execute("SELECT category, SUM(amount) "
                   "FROM expenses GROUP BY category ORDER BY SUM(amount) DESC, category")
    return cursor.fetchall()


def number_category():
    expense_categories = []
    all_expenses = select_sql_category()
    for category in all_expenses:
        expense_categories.append(category[0])
    return expense_categories


def sql_calculate_total_price(file_path="expenses.db"):
    connection = sqlite3.connect(file_path)
    cursor = connection.cursor()
    cursor.execute("SELECT SUM(amount) FROM expenses")
    return cursor.fetchall()


def sql_calculate_total_price_by_category(user_category, file_path="expenses.db"):
    connection = sqlite3.connect(file_path)
    cursor = connection.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses WHERE category = ?",
                   (user_category,))
    return cursor.fetchall()


def sql_delete_category(user_id, file_path="expenses.db"):
    connection = sqlite3.connect(file_path)
    cursor = connection.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (user_id,))
    if cursor.rowcount == 0:
        connection.close()
        raise ValueError("Такого ID нету в списке")
    else:
        connection.commit()
        connection.close()
