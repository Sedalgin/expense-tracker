import sqlite3
import pytest
from faker import Faker
from storage import crete_table_expenses
from storage import select_sql_category
from expense import Expense
from storage import save_expenses
from storage import load_expenses
from storage import insert_sql
from storage import sql_calculate_total_price
from storage import sql_delete_category
from storage import select_sql
from calculations import category_by_number
from storage import sql_calculate_total_price_by_category


def calculate_key_value_add_dictionary(expense_list):
    expense_dict = {}
    for tuple_category_amount in expense_list:
        category, amount = tuple_category_amount[0], tuple_category_amount[1]
        if category not in expense_dict:
            expense_dict[category] = amount
        else:
            expense_dict[category] += amount

    return expense_dict


@pytest.fixture
def preparing_an_sql_file(tmp_path):
    fake = Faker("uk_UA")
    test_1 = tmp_path / "test_insert_sql.db"
    crete_table_expenses(test_1)
    expense = []
    for _ in range(1000):
        category = fake.word()
        amount = fake.random_int(1, 10000)
        insert_sql(category, amount, test_1)
        expense.append((category, amount))

    return test_1, expense


@pytest.mark.parametrize("category_1,amount",
                         [('пиво', 200),
                          ("машина", 1)])
def test_insert_sql(category_1, amount, tmp_path):
    test_1 = tmp_path / "test_insert_sql.db"
    crete_table_expenses(test_1)
    insert_sql(category_1, amount, test_1)
    connection = sqlite3.connect(test_1)
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM expenses")
    assert cursor.fetchall()[0] == (1, category_1, amount)


@pytest.mark.parametrize("category_2, amount", [
    ("пиво", 0),
    ("машина", -10000)])
def test_insert_sql_01(category_2, amount, tmp_path):
    test_1 = tmp_path / "test_insert_sql_01.db"
    crete_table_expenses(test_1)
    with pytest.raises(ValueError):
        insert_sql(category_2, amount, test_1)


def test_select_sql(tmp_path):
    test_1 = tmp_path / "test_select_sql.db"
    crete_table_expenses(test_1)
    assert select_sql_category(test_1) == []


def test_select_sql_1(preparing_an_sql_file):
    test_1, expense = preparing_an_sql_file
    resulting_dictionary = calculate_key_value_add_dictionary(expense)
    desc_expenses = sorted(resulting_dictionary.items(), key=lambda item: (-item[1], item[0]))
    assert desc_expenses == select_sql_category(test_1)


def test_sql_calculate_total_price(preparing_an_sql_file):
    test_1, expense = preparing_an_sql_file
    count = 0
    for amount in expense:
        count += amount[1]
    assert count == sql_calculate_total_price(test_1)[0][0]


@pytest.mark.parametrize("number", [1, 2, 3, 4, 10])
def test_sql_calculate_total_price_by_category(number, preparing_an_sql_file):
    test_1, expense = preparing_an_sql_file
    expense_category = [category[0] for category in expense]
    category_check = category_by_number(number, expense_category)
    resulting_dictionary = calculate_key_value_add_dictionary(expense)
    tuple_for_checks = (category_check, resulting_dictionary[category_check])
    assert sql_calculate_total_price_by_category(category_check, test_1)[0] == tuple_for_checks


@pytest.mark.parametrize("number", [1, 2, 3, 4, 10])
def test_sql_delete(number, preparing_an_sql_file):
    test_1, expense = preparing_an_sql_file
    missing_id = len(select_sql(test_1))+1
    with pytest.raises(ValueError):
        sql_delete_category(missing_id, test_1)
    sql_delete_category(number, test_1)
    expense_id = [x[0] for x in select_sql(test_1)]
    assert number not in expense_id
    assert len(select_sql(test_1)) + 1 == len(expense)


def test_save_expenses(tmp_path):
    test_list = []
    test_1 = Expense("Такси", 150)
    test_text = tmp_path / "test_save_expenses.json"
    x = test_1.to_dict()
    test_list.append(x)
    save_expenses(test_list, test_text)
    y = load_expenses(test_text)
    assert test_list == y

    test_2 = Expense(y[0]["Категория"], y[0]["Сумма"])

    assert test_1.category == test_2.category
    assert test_1.amount == test_2.amount

    test_2.change_amount(200)

    assert test_2.amount == 200
    assert test_1.amount == 150

    test_list_1 = []
    test_text_1 = tmp_path / "test_save_expenses_1.json"
    x = test_2.to_dict()
    test_list_1.append(x)
    save_expenses(test_list_1, test_text_1)
    y_1 = load_expenses(test_text_1)
    test_3 = Expense(y_1[0]["Категория"], y_1[0]["Сумма"])
    assert test_list_1 == y_1
    assert test_3.amount == 200
