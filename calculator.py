"""Расчёт скидки."""
from decimal import ROUND_HALF_UP, Decimal


def apply_discount(amount: Decimal, percent: int) -> Decimal:
    if amount < 0 or not 0 <= percent <= 100:
        raise ValueError("Некорректная сумма или процент")
    result = amount * (Decimal(100 - percent) / Decimal(100))
    return result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
