from typing import List, Dict

def add_expense(expenses: List[Dict], category: str, amount: float, date: str) -> None:
    """Добавить трату в список."""
    expenses.append({"category": category, "amount": amount, "date": date})


def total_between(expenses: List[Dict], date_from: str, date_to: str) -> float:
    """Сумма трат за период [date_from, date_to] (даты в формате YYYY-MM-DD)."""
    return sum(e["amount"] for e in expenses if date_from <= e["date"] <= date_to)


def total_by_category(expenses: List[Dict], category: str) -> float:
    """Сумма трат по конкретной категории."""
    return sum(e["amount"] for e in expenses if e["category"] == category)


def top_category(expenses: List[Dict]) -> str:
    if not expenses:
        return ""
    totals: Dict[str, float] = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0.0) + e["amount"]
    return max(totals, key=totals.get)


def print_report(expenses: List[Dict], date_from: str, date_to: str) -> None:
    """Печать отчёта по расходам."""
    print(f"Всего трат: {len(expenses)}")
    print(f"Сумма за период {date_from}..{date_to}: {total_between(expenses, date_from, date_to):.2f}")
    print(f"Категория с макс. тратами: {top_category(expenses)}")


def demo() -> None:
    expenses: List[Dict] = []

    add_expense(expenses, "Еда", 25.50, "2024-09-01")
    add_expense(expenses, "Транспорт", 3.00, "2024-09-01")
    add_expense(expenses, "Еда", 40.00, "2024-09-05")
    add_expense(expenses, "Развлечения", 60.00, "2024-09-10")
    add_expense(expenses, "Еда", 15.00, "2024-10-01")

    print("=== Демонстрация (структурный стиль) ===")
    print_report(expenses, "2024-09-01", "2024-09-30")
    print(f"Сумма по категории 'Еда': {total_by_category(expenses, 'Еда'):.2f}")
    print(f"Сумма по категории 'Транспорт': {total_by_category(expenses, 'Транспорт'):.2f}")


if __name__ == "__main__":
    demo()