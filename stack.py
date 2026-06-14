"""Модуль с реализацией стека для отмены операций"""

class Stack:
    """Реализует структуру данных LIFO для хранения истории расходов"""
    def __init__(self):
        """Создаёт пустой стек"""
        self.items = []

    def push(self, item):
        """Добавляет элемент на вершину стека"""
        self.items.append(item)

    def pop(self):
        """Удаляет и возвращает верхний элемент стека. Возвращает None, если стек пуст"""
        if self.is_empty():
            return None
        return self.items.pop()

    def is_empty(self):
        """Проверяет, пуст ли стек. Возвращает True, если элементов нет"""
        return len(self.items) == 0