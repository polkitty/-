"""Основной модуль с классом BudgetAssistant, управляющим всеми расходами"""

from models import Expense
from stack import Stack
from tree import ExpenseTree


class BudgetAssistant:
    """Управляет расходами, префиксными суммами, категориями, стеком отмены и деревом"""
    
    def __init__(self, days_in_month: int = 31):
        """Инициализирует все структуры данных для хранения расходов за месяц"""
        self.days_in_month = days_in_month
        # массив списков расходов по дням (индекс от 0 до 31, день 1 соответствует индексу 1)
        self.expenses_by_day = [[] for _ in range(days_in_month + 1)]
        # сумма расходов за каждый день
        self.daily_totals = [0] * (days_in_month + 1)
        # префиксные суммы для быстрых запросов суммы за период
        self.prefix_sums = [0] * (days_in_month + 1)
        # словарь для хранения общей суммы по каждой категории
        self.category_totals = {}
        # стек для отмены последних операций
        self.undo_stack = Stack()
        # бинарное дерево для хранения расходов
        self.expense_tree = ExpenseTree()

    def add_expense(self, day: int, amount: float, category: str):
        """
        Добавляет новый расход во все структуры данных.
        
        Проверяет корректность дня и суммы, затем обновляет:
        - Массив расходов по дням
        - Ежедневные итоги
        - Итоги по категориям
        - Стек отмены
        - Дерево расходов
        - Префиксные суммы
        """
        if day < 1 or day > self.days_in_month:
            print('Ошибка: неверный день месяца')
            return
        if amount <= 0:
            print('Ошибка: сумма должна быть положительной')
            return
        
        expense = Expense(day, amount, category)
        
        # обновляем основное хранилище
        self.expenses_by_day[day].append(expense)
        self.daily_totals[day] += amount
        
        # обновляем категории
        if category not in self.category_totals:
            self.category_totals[category] = 0
        self.category_totals[category] += amount
        
        # сохраняем для отмены и в дерево
        self.undo_stack.push(expense)
        self.expense_tree.insert(expense)
        
        # перестраиваем префиксные суммы для быстрых будущих запросов
        self._rebuild_prefix_sums()
        print('Расход добавлен')

    def _rebuild_prefix_sums(self):
        """
        Перестраивает массив префиксных сумм на основе daily_totals.
        
        Позволяет в дальнейшем получать сумму за любой период за O(1).
        """
        self.prefix_sums[0] = 0
        for day in range(1, self.days_in_month + 1):
            self.prefix_sums[day] = self.prefix_sums[day - 1] + self.daily_totals[day]

    def get_period_sum(self, start_day: int, end_day: int):
        """
        Возвращает сумму расходов за период с start_day по end_day.
        
        Использует префиксные суммы для ответа за O(1).
        Возвращает None при некорректных границах периода.
        """
        if start_day < 1 or end_day > self.days_in_month or start_day > end_day:
            print('Ошибка: неверный период')
            return None
        return self.prefix_sums[end_day] - self.prefix_sums[start_day - 1]
    
    def find_max_expense_day(self):
        """
        Выполняет линейный поиск дня с максимальной суммой расходов.
        
        Возвращает кортеж (день, сумма).
        """
        max_day = 1
        max_sum = self.daily_totals[1]
        for day in range(2, self.days_in_month + 1):
            if self.daily_totals[day] > max_sum:
                max_sum = self.daily_totals[day]
                max_day = day
        return max_day, max_sum
    
    def sort_categories_by_total(self):
        """
        Сортирует категории по убыванию суммы трат методом вставки.
        
        Возвращает список кортежей (категория, сумма).
        """
        items = list(self.category_totals.items())
        # сортировка вставками (по убыванию)
        for i in range(1, len(items)):
            current = items[i]
            j = i - 1
            while j >= 0 and items[j][1] < current[1]:
                items[j + 1] = items[j]
                j -= 1
            items[j + 1] = current
        return items

    def undo_last_expense(self):
        """
        Отменяет последний добавленный расход, удаляя его из всех структур.
        
        Расход извлекается из стека, затем удаляется из массива,
        ежедневных итогов, категорий, а также перестраиваются префиксные суммы.
        """
        last_expense = self.undo_stack.pop()
        if last_expense is None:
            print('Нет действий для отмены')
            return
        
        day = last_expense.day
        amount = last_expense.amount
        category = last_expense.category
        
        self.expenses_by_day[day].remove(last_expense)
        self.daily_totals[day] -= amount
        self.category_totals[category] -= amount
        
        # удаляем категорию, если её сумма стала нулевой
        if self.category_totals[category] == 0:
            del self.category_totals[category]
        
        self._rebuild_prefix_sums()
        print('Последний расход отменен')

    def print_all_expenses(self):
        """Выводит все расходы в порядке возрастания дней из массива"""
        print('Все расходы по дням:')
        has_expenses = False
        for day in range(1, self.days_in_month + 1):
            if self.expenses_by_day[day]:
                has_expenses = True
                for expense in self.expenses_by_day[day]:
                    print(expense)
        if not has_expenses:
            print('Расходов пока нет')

    def print_tree_expenses(self):
        """Выводит все расходы из бинарного дерева в порядке возрастания дней"""
        print('Расходы из дерева в порядке дней:')
        self.expense_tree.print_in_order()