"""
Главный модуль с пользовательским интерфейсом командной строки.

Обеспечивает взаимодействие пользователя с бюджетным помощником: вывод меню, ввод данных, вызов методов BudgetAssistant.
"""

from budget import BudgetAssistant


def input_int(message):
    """
    Запрашивает у пользователя целое число
    """
    while True:
        try:
            return int(input(message))
        except ValueError:
            print('Ошибка: нужно ввести целое число')


def input_float(message):
    """
    Запрашивает у пользователя вещественное число
    """
    while True:
        try:
            return float(input(message))
        except ValueError:
            print('Ошибка: нужно ввести число')


def print_menu():
    """Выводит главное меню программы с перечнем всех доступных действий"""
    print('\nБЮДЖЕТНЫЙ ПОМОЩНИК\n')
    print('Возможности программы:')
    print(' 1. Добавить расход')
    print(' 2. Узнать сумму расходов за период')
    print(' 3. Найти день с максимальным расходом')
    print(' 4. Показать категории по сумме трат')
    print(' 5. Отменить последний добавленный расход')
    print(' 6. Показать все расходы')
    print(' 7. Показать расходы из дерева')
    print(' 0. Выход')


def main():
    """
    Главный цикл программы.

    Создаёт экземпляр BudgetAssistant на 31 день (стандартный месяц).
    Бесконечно выводит меню и обрабатывает команды пользователя:
    - Для пунктов 1-4 запрашивает дополнительные данные
    - Для пунктов 5-7 вызывает соответствующие методы
    - При выборе 0 завершает работу
    """
    assistant = BudgetAssistant(days_in_month=31)

    while True:
        print_menu()
        choice = input('\nВыберите действие: ').strip()

        if choice == '1':
            # добавление расхода: день, сумма, категория
            day = input_int('Введите день месяца: ')
            amount = input_float('Введите сумму расхода: ')
            category = input('Введите категорию: ')
            assistant.add_expense(day, amount, category)

        elif choice == '2':
            # запрос суммы за период
            start_day = input_int('Введите начальный день: ')
            end_day = input_int('Введите конечный день: ')
            result = assistant.get_period_sum(start_day, end_day)
            if result is not None:
                print(f'Сумма расходов за период: {result} руб.')

        elif choice == '3':
            # поиск дня с максимальным расходом
            day, total = assistant.find_max_expense_day()
            print(f'День с максимальным расходом: {day}')
            print(f'Сумма расходов: {total} руб.')

        elif choice == '4':
            # вывод категорий, отсортированных по сумме трат
            sorted_categories = assistant.sort_categories_by_total()
            if not sorted_categories:
                print('Категорий пока нет')
            else:
                print('Категории по сумме трат:')
                for category, total in sorted_categories:
                    print(f'{category}: {total} руб.')

        elif choice == '5':
            # отмена последнего добавленного расхода
            assistant.undo_last_expense()

        elif choice == '6':
            # вывод всех расходов из массива
            assistant.print_all_expenses()

        elif choice == '7':
            # вывод всех расходов из бинарного дерева
            assistant.print_tree_expenses()

        elif choice == '0':
            # завершение программы
            print('Выход из программы')
            break

        else:
            # обработка неверной команды
            print('Ошибка: неизвестная команда')


if __name__ == '__main__':
    main()