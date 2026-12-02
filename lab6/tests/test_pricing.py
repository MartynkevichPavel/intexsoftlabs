import pytest

from app.pricing import (
    Order,
    MIN_ORDER,
    price_per_page,
    volume_discount,
    total_price,
    quote,
)


# --- price_per_page ---

def test_price_per_page_bw():
    assert price_per_page("bw") == 3.0


def test_price_per_page_color():
    assert price_per_page("color") == 10.0


def test_price_per_page_bw_duplex():
    assert price_per_page("bw", duplex=True) == 2.0


def test_price_per_page_color_duplex():
    assert price_per_page("color", duplex=True) == 5.0


def test_price_per_page_unknown_color_raises():
    with pytest.raises(ValueError):
        price_per_page("sepia")  # type: ignore[arg-type]


# --- volume_discount ---

def test_volume_discount_none():
    assert volume_discount(99) == 0.0


def test_volume_discount_5_percent():
    assert volume_discount(100) == 0.05
    assert volume_discount(499) == 0.05


def test_volume_discount_10_percent():
    assert volume_discount(500) == 0.10
    assert volume_discount(999) == 0.10


def test_volume_discount_15_percent():
    assert volume_discount(1000) == 0.15
    assert volume_discount(5000) == 0.15


def test_volume_discount_negative_raises():
    with pytest.raises(ValueError):
        volume_discount(-1)


# --- total_price ---

def test_total_zero_pages():
    assert total_price(Order(pages=0)) == 0.0


def test_total_small_order_minimum():
    # 1 страница ч/б = 3 руб., но минимум 10 руб.
    assert total_price(Order(pages=1)) == MIN_ORDER


def test_total_bw_no_discount():
    # 50 страниц ч/б = 150 руб., без скидки
    assert total_price(Order(pages=50)) == 150.0


def test_total_bw_with_5_percent():
    # 100 страниц ч/б = 300 руб., скидка 5 % → 285
    assert total_price(Order(pages=100)) == 285.0


def test_total_color_with_10_percent():
    # 500 страниц цвет = 5000 руб., скидка 10 % → 4500
    assert total_price(Order(pages=500, color="color")) == 4500.0


def test_total_bw_duplex_with_15_percent():
    # 1000 страниц ч/б duplex: 2 руб./стр. = 2000, скидка 15 % → 1700
    assert total_price(Order(pages=1000, duplex=True)) == 1700.0


def test_total_negative_pages_raises():
    with pytest.raises(ValueError):
        total_price(Order(pages=-5))


# --- quote (обёртка) ---

def test_quote_bw():
    assert quote(50) == 150.0


def test_quote_color_duplex():
    # 200 страниц цвет duplex: 5 руб./стр. = 1000, скидка 5 % → 950
    assert quote(200, color="color", duplex=True) == 950.0