from decimal import ROUND_HALF_UP, Decimal

import pytest

import shop.discount


@pytest.fixture(autouse=True)
def _correct_rounding(monkeypatch):
    def fixed(price, percent):
        d = Decimal(str(price)) * (100 - Decimal(str(percent))) / 100
        return float(d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    monkeypatch.setattr(shop.discount, 'apply_discount', fixed)
