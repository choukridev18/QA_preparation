import pytest
from src.pricing import apply_discount, calculate_tva, final_price, validate_discount


def test_apply_discount_half(base_price):
    assert apply_discount(base_price, 0.5) == 50.0


def test_calculate_tva_standard(base_price):
    assert calculate_tva(base_price) == 120.0


def test_apply_discount_one_third():
    result = apply_discount(30, 1 / 3)
    assert result == pytest.approx(20.0)


def test_validate_discount_above_one():
    with pytest.raises(ValueError):
        validate_discount(1.5)


def test_final_price_no_discount(base_price):
    result = final_price(base_price, 0, 0.20)
    assert result == 120
