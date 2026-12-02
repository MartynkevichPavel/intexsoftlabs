# main.py
from typing import Dict, List, Tuple


def add_expense(expenses: List[dict], category: str, amount: float, date: str) -> None:
    if amount < 0:
        raise ValueError("amount must be >= 0")
    expenses.append({"category": category, "amount": amount, "date": date})


def sum_period(expenses: List[dict], start: str, end: str) -> float:
    return sum(e["amount"] for e in expenses if start <= e["date"] <= end)


def sum_by_category(expenses: List[dict], category: str) -> float:
    return sum(e["amount"] for e in expenses if e["category"] == category)


def top_category(expenses: List[dict]) -> Tuple[str, float]:
    if not expenses:
        raise ValueError("no expenses")
    totals: Dict[str, float] = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0.0) + e["amount"]
    return max(totals.items(), key=lambda x: x[1])


def categories(expenses: List[dict]) -> List[str]:
    return sorted({e["category"] for e in expenses})