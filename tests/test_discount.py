import pytest

import shop.discount


def apply_discount(*a):
    return shop.discount.apply_discount(*a)


def test_whole_numbers():
    assert apply_discount(100, 10) == 90.0


def test_no_discount():
    assert apply_discount(42.5, 0) == 42.5


def test_full_discount():
    assert apply_discount(42.5, 100) == 0.0


@pytest.mark.parametrize("percent", [-1, 101])
def test_rejects_bad_percent(percent):
    with pytest.raises(ValueError):
        apply_discount(10, percent)


def test_rejects_negative_price():
    with pytest.raises(ValueError):
        apply_discount(-1, 10)


def test_rounds_half_up_to_cents():
    # DG-1: 10.05 with 10% off is 9.045, which must round half up to 9.05.
    assert apply_discount(10.05, 10) == 9.05
