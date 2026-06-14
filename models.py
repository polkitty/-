"""Файл для классов данных"""

class Expense:
    """Представляет один расход пользователя"""
    def __init__(self, day: int, amount: float, category: str):
        """Инициализирует расход с указанием дня, суммы и категории"""
        self.day = day
        self.amount = amount
        self.category = category

    def __repr__(self):
        """Возвращает строковое представление расхода для отладки и вывода"""
        return f'День {self.day}: {self.amount} руб. ({self.category})'