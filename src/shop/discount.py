"""Price discounts for the demo shop."""

from decimal import ROUND_HALF_UP, Decimal


def apply_discount(price: float, percent: float) -> float:
    """Return the price after a percentage discount, in currency units (2 decimals).

    Raises ValueError if the price is negative or the percentage is outside 0-100.
    """
    if price < 0:
        raise ValueError("price must not be negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")

    # Work in Decimal (built from the string form, so 10.05 stays exactly 10.05)
    # and round half up to cents: 10.05 with 10% off is 9.045, which becomes 9.05.
    discounted = Decimal(str(price)) * (Decimal(100) - Decimal(str(percent))) / Decimal(100)
    return float(discounted.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def discounted_total(prices, percent):
    """Sum of each price after the discount, rounded per item."""
    return round(sum(apply_discount(p, percent) for p in prices), 2)
