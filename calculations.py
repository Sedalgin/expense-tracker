from storage import select_sql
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


def check_select_category(user_input):
    expense_id = []
    for id_user in select_sql():
        expense_id.append(id_user[0])
    if user_input not in expense_id:
        raise ValueError("Такого ID нету в базе")
