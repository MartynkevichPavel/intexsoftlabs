from typing import List, Dict, Optional
from datetime import date as Date


class Expense:
    """Одна трата."""

    def __init__(self, category: str, amount: float, date: str) -> None:
        self.category = category
        self.amount = amount
        self.date = date

    def __repr__(self) -> str:
        return f"Expense({self.category!r}, {self.amount}, {self.date!r})"


class ExpenseBook:
    def __init__(self) -> None:
        self._expenses: List[Expense] = []

    def add(self, category: str, amount: float, date: str) -> None:
        self._expenses.append(Expense(category, amount, date))

    def total_between(self, date_from: str, date_to: str) -> float:
        return sum(e.amount for e in self._expenses
                   if date_from <= e.date <= date_to)

    def total_by_category(self, category: str) -> float:
        return sum(e.amount for e in self._expenses if e.category == category)

    def top_category(self) -> Optional[str]:
        if not self._expenses:
            return None
        totals: Dict[str, float] = {}
        for e in self._expenses:
            totals[e.category] = totals.get(e.category, 0.0) + e.amount
        return max(totals, key=totals.get)

    def __len__(self) -> int:
        return len(self._expenses)

    def report(self, date_from: str, date_to: str) -> None:
        print(f"Всего трат: {len(self)}") 
        print(f"Сумма за период {date_from}..{date_to}: "
              f"{self.total_between(date_from, date_to):.2f}")
        print(f"Категория c макс. тратами: {self.top_category()}")


def demo() -> None:
    book = ExpenseBook()

    book.add("Еда", 25.50, "2024-09-01")
    book.add("Транспорт", 3.00, "2024-09-01")
    book.add("Еда", 40.00, "2024-09-05")
    book.add("Развлечения", 60.00, "2024-09-10")
    book.add("Еда", 15.00, "2024-10-01")

    print("=== Демонстрация (ООП-стиль) ===")
    book.report("2024-09-01", "2024-09-30")
    print(f"Сумма по категории 'Еда': {book.total_by_category('Еда'):.2f}")
    print(f"Сумма по категории 'Транспорт': {book.total_by_category('Транспорт'):.2f}")


if __name__ == "__main__":
    demo()