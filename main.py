from calculations import category_by_number
from calculations import LIST_OF_CATEGORIES_TO_CHOOSE_FROM
from storage import sql_calculate_total_price
from storage import sql_calculate_total_price_by_category
from storage import sql_delete_category
from storage import number_category
from storage import select_sql
from calculations import show_list_of_categories
from storage import insert_sql
from storage import crete_table_expenses
from storage import checking_for_an_empty_table


crete_table_expenses()  # Создается таблица SQL


def main():
    flag = True

    while flag:

        print("Добавить расход — 1")
        print("Вывести расходы — 2")
        print("Общая сумма — 3")
        print("Выберите категорию растрат - 4")
        print("Удаление расхода - 5")
        print("Выход — 6")

        try:
            user_input = int(input("Сделайте свой выбор: "))
        except ValueError:
            print("Надо ввести число!")
            continue

        if user_input == 1:
            for number, category in enumerate(LIST_OF_CATEGORIES_TO_CHOOSE_FROM, start=1):
                print(f"{number} - {category}")
            try:
                category_number = int(input("Выберите категорию растрат с списка: "))
            except ValueError:
                print("Надо ввести число!")
                continue
            try:
                category_from_list = category_by_number(category_number,
                                                        LIST_OF_CATEGORIES_TO_CHOOSE_FROM)
            except ValueError as e:
                print(e)
                continue
            try:
                summ = int(input("Потраченная сумма: "))
            except ValueError:
                print("Надо ввести число!")
                continue
            try:
                insert_sql(category_from_list, summ)
            except ValueError as e:
                print(e)
                continue
        try:
            checking_for_an_empty_table()
        except ValueError as e:
            print(e)
        else:
            if user_input == 2:
                print("Всего расходов по категориям")
                for y, x in enumerate(select_sql()):
                    print(f"{y+1} - {x[0]} - {x[1]} гривен")

            elif user_input == 3:
                print(f"Общая сумма расходов составила {sql_calculate_total_price()[0][0]} грн.")

            elif user_input == 4:
                show_list_of_categories(select_sql())
                try:
                    user_input = int(input("Введите число категории: "))
                except ValueError:
                    print("Надо ввести число")
                    continue
                try:
                    category = category_by_number(user_input, number_category())
                except ValueError as e:
                    print(e)
                    continue
                else:
                    if sql_calculate_total_price_by_category(category)[0][0] is None:
                        print("Ошибка")
                    else:
                        print(f"{sql_calculate_total_price_by_category(category)[0][0]} - "
                              f"{sql_calculate_total_price_by_category(category)[0][1]} грн.")

            elif user_input == 5:
                show_list_of_categories(select_sql())
                try:
                    user_input = int(input("Введите число категории: "))
                except ValueError:
                    print("Надо ввести число")
                    continue
                try:
                    category = category_by_number(user_input, number_category())
                except ValueError as e:
                    print(e)
                    continue
                else:
                    sql_delete_category(category)
                    print(f"Категория '{category}' успешно удалена")

        if user_input == 6:
            flag = False
            print("Програма завершила работу")


if __name__ == "__main__":
    main()
