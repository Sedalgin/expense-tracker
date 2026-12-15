import sqlite3
import pytest
from faker import Faker
from storage import crete_table_expenses
from storage import select_sql
from expense import Expense
from storage import save_expenses
from storage import load_expenses
from storage import insert_sql


@pytest.fixture
def category_1(tmp_path):
    fake = Faker("uk_UA")
    test_1 = tmp_path / "test_insert_sql.db"
    crete_table_expenses(test_1)
    expense = []
    for _ in range(10):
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
    assert select_sql(test_1) == []


def test_select_sql_1(category_1):
    test_1, expense = category_1
    expense_dict = {}
    for x in expense:
        category, amount = x[0], x[1]
        if category not in expense_dict:
            expense_dict[category] = amount
        else:
            expense_dict[category] += amount
    desc_expenses = sorted(expense_dict.items(), key=lambda item: item[1], reverse=True)
    assert desc_expenses == select_sql(test_1)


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
