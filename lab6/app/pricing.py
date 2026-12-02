"""Калькулятор стоимости печати в типографии вуза.

Правила тарификации (учебные, упрощённые):
- Базовая цена за страницу зависит от цветности:
    * ч/б (bw)   — 3 руб./стр.
    * цветная (color) — 10 руб./стр.
- Скидка за объём (применяется к сумме по страницам):
    * от 100 страниц — 5 %
    * от 500 страниц — 10 %
    * от 1000 страниц — 15 %
- Доплата за двустороннюю печать (duplex): −1 руб./стр. к цене страницы,
  но не ниже 1 руб./стр. для ч/б и 5 руб./стр. для цветной.
- Минимальный заказ — 10 руб.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

ColorMode = Literal["bw", "color"]

PRICE_PER_PAGE: dict[str, float] = {
    "bw": 3.0,
    "color": 10.0,
}

DUPLEX_DISCOUNT_PER_PAGE: dict[str, float] = {
    "bw": 1.0,
    "color": 5.0,
}

VOLUME_DISCOUNTS: list[tuple[int, float]] = [
    (1000, 0.15),
    (500, 0.10),
    (100, 0.05),
]

MIN_ORDER = 10.0


@dataclass(frozen=True)
class Order:
    pages: int
    color: ColorMode = "bw"
    duplex: bool = False


def price_per_page(color: ColorMode, duplex: bool = False) -> float:
    """Цена за одну страницу с учётом цветности и двусторонней печати."""
    if color not in PRICE_PER_PAGE:
        raise ValueError(f"unknown color mode: {color}")
    base = PRICE_PER_PAGE[color]
    if duplex:
        base -= DUPLEX_DISCOUNT_PER_PAGE[color]
    return base


def volume_discount(pages: int) -> float:
    """Доля скидки за объём (0.0, 0.05, 0.10, 0.15)."""
    if pages < 0:
        raise ValueError("pages must be >= 0")
    for threshold, discount in VOLUME_DISCOUNTS:
        if pages >= threshold:
            return discount
    return 0.0


def total_price(order: Order) -> float:
    """Итоговая стоимость заказа с учётом скидки за объём и минимума."""
    if order.pages < 0:
        raise ValueError("pages must be >= 0")
    if order.pages == 0:
        return 0.0

    per_page = price_per_page(order.color, order.duplex)
    subtotal = per_page * order.pages
    discount = volume_discount(order.pages)
    total = subtotal * (1 - discount)

    if total < MIN_ORDER:
        total = MIN_ORDER
    return round(total, 2)


def quote(pages: int, color: ColorMode = "bw", duplex: bool = False) -> float:
    """Удобная обёртка: посчитать стоимость без создания Order."""
    return total_price(Order(pages=pages, color=color, duplex=duplex))