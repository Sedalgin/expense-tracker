import sqlite3


LIST_OF_CATEGORIES_TO_CHOOSE_FROM = ["Продукты", "Жилье", "Транспорт", "Здоровье", "Шопинг"]


def normalize_category(text):
    text = text.strip().lower()
    return text


def category_by_number(number, expense_list):
    if number > len(expense_list):
        raise ValueError("Категории под таким номером нету в списке")
    elif number <= 0:
        raise ValueError("Категории под таким номером нету в списке (0 и значение меньше 0)")
    else:
        return expense_list[number-1]


def calculate_total_price(general):
    total_price = 0
    for spending in general:
        total_price += spending["Сумма"]
    return total_price


def total_by_category(expense_list):
    product_dictionary = {}
    if len(expense_list) > 0:
        for spending in expense_list:
            product = spending['Категория']
            product_dictionary[normalize_category(product)] = 0

        for spending in expense_list:
            items = normalize_category(spending['Категория'])
            summa_items = spending["Сумма"]
            if items in product_dictionary:
                product_dictionary[items] += summa_items

        return product_dictionary
    else:
        return {}


def filter_by_min_amount(expense_list, min_amount):
    filter_list = []
    for spending in expense_list:
        if spending["Сумма"] >= min_amount:
            filter_list.append(spending)
    return filter_list


def show_list_of_categories(expenses_list):
    for number, category in enumerate(expenses_list):
        print(f"{number+1} - {category[0]}")


def select_sql():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC")
    return cursor.fetchall()


def number_category():
    expense_categories = []
    all_expenses = select_sql()
    for category in all_expenses:
        expense_categories.append(category[0])
    return expense_categories


def sql_calculate_total_price():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()
    cursor.execute("SELECT SUM(amount) FROM expenses")
    return cursor.fetchall()


def sql_calculate_total_price_by_category(user_category):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses WHERE category = ?",
                   (user_category,))
    return cursor.fetchall()


def sql_delete_category(user_category):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()
    cursor.execute("DELETE FROM expenses WHERE category = ?", (user_category,))
    connection.commit()
    return cursor.fetchall()
