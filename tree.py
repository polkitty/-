"""Модуль с бинарным деревом поиска для хранения расходов по дням"""

class TreeNode:
    """Узел бинарного дерева, хранящий все расходы за один день"""
    
    def __init__(self, day, expense):
        """Создаёт узел с указанным днём и первым расходом"""
        self.day = day
        self.expenses = [expense]  # в день может быть несколько расходов
        self.left = None
        self.right = None


class ExpenseTree:
    """Бинарное дерево поиска для хранения расходов с сортировкой по дням"""
    
    def __init__(self):
        """Инициализирует пустое дерево"""
        self.root = None

    def insert(self, expense):
        """Вставляет новый расход в дерево, используя день в качестве ключа"""
        self.root = self._insert_recursive(self.root, expense)

    def _insert_recursive(self, node, expense):
        """
        Рекурсивно находит место для вставки расхода.        
        Если день уже существует, расход добавляется в список узла, иначе создаётся новый узел.
        """
        if node is None:
            return TreeNode(expense.day, expense)
        if expense.day < node.day:
            node.left = self._insert_recursive(node.left, expense)
        elif expense.day > node.day:
            node.right = self._insert_recursive(node.right, expense)
        else:  # день совпадает - добавляем в существующий узел
            node.expenses.append(expense)
        return node

    def print_in_order(self):
        """Выводит все расходы в порядке возрастания дней (лево-корень-право)"""
        if self.root is None:
            print("Дерево пустое.")
        else:
            self._print_in_order_recursive(self.root)

    def _print_in_order_recursive(self, node):
        """Рекурсивно обходит дерево и печатает расходы из каждого узла"""
        if node is None:
            return
        self._print_in_order_recursive(node.left)
        for expense in node.expenses:
            print(expense)
        self._print_in_order_recursive(node.right)