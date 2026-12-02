import pytest
from main import (
    add_expense, sum_period, sum_by_category, top_category, categories,
)


def make():
    return [
        {"category": "food", "amount": 100.0, "date": "2024-01-05"},
        {"category": "transport", "amount": 50.0, "date": "2024-01-10"},
        {"category": "food", "amount": 200.0, "date": "2024-02-01"},
    ]


# add_expense
def test_add_expense_ok():
    ex = []
    add_expense(ex, "food", 10.5, "2024-01-01")
    assert ex == [{"category": "food", "amount": 10.5, "date": "2024-01-01"}]


def test_add_expense_zero_amount_allowed():
    ex = []
    add_expense(ex, "food", 0, "2024-01-01")
    assert ex[0]["amount"] == 0


def test_add_expense_negative_raises():
    with pytest.raises(ValueError):
        add_expense([], "food", -1, "2024-01-01")


# sum_period
def test_sum_period_inclusive():
    assert sum_period(make(), "2024-01-01", "2024-01-31") == 150.0


def test_sum_period_full_range():
    assert sum_period(make(), "2024-01-01", "2024-12-31") == 350.0


def test_sum_period_empty_result():
    assert sum_period(make(), "2023-01-01", "2023-12-31") == 0


def test_sum_period_empty_list():
    assert sum_period([], "2024-01-01", "2024-12-31") == 0


# sum_by_category
def test_sum_by_category_food():
    assert sum_by_category(make(), "food") == 300.0


def test_sum_by_category_missing():
    assert sum_by_category(make(), "unknown") == 0


# top_category
def test_top_category_food():
    assert top_category(make()) == ("food", 300.0)


def test_top_category_single():
    ex = [{"category": "x", "amount": 5, "date": "2024-01-01"}]
    assert top_category(ex) == ("x", 5)


def test_top_category_empty_raises():
    with pytest.raises(ValueError):
        top_category([])


# categories
def test_categories_sorted_unique():
    assert categories(make()) == ["food", "transport"]


def test_categories_empty():
    assert categories([]) == []