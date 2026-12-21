"""Бизнес-логика магазина."""
from dataclasses import dataclass
from decimal import Decimal

from calculator import apply_discount


class ShopError(Exception):
    """Ошибка заказа."""


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: Decimal
    stock: int


CATALOG = {
    p.sku: p
    for p in (
        Product("LAP-01", "Ноутбук", Decimal("350000.00"), 4),
        Product("MOU-02", "Мышь", Decimal("7500.00"), 20),
        Product("KEY-03", "Клавиатура", Decimal("15000.00"), 12),
        Product("MON-04", "Монитор", Decimal("90000.00"), 6),
        Product("HDP-05", "Наушники", Decimal("18000.00"), 8),
    )
}
PROMOCODES = {"STUDENT10": 10, "VIP15": 15}
FREE_DELIVERY_FROM = Decimal("80000.00")
DELIVERY_PRICE = Decimal("2500.00")


def build_order(items: list[tuple[str, int]], promo: str = "") -> dict:
    """items: пары (артикул, количество). Порог доставки считается после скидки."""
    if not items:
        raise ShopError("Корзина пуста")
    totals: dict[str, int] = {}
    for sku, qty in items:
        sku = sku.strip().upper()
        if sku not in CATALOG:
            raise ShopError(f"Неизвестный артикул: {sku}")
        if qty <= 0:
            raise ShopError("Количество должно быть больше нуля")
        totals[sku] = totals.get(sku, 0) + qty

    lines, subtotal = [], Decimal("0")
    for sku, qty in totals.items():
        product = CATALOG[sku]
        if qty > product.stock:
            raise ShopError(f"{product.name}: запрошено {qty}, на складе {product.stock}")
        cost = product.price * qty
        subtotal += cost
        lines.append({"sku": sku, "name": product.name, "quantity": qty, "cost": str(cost)})

    code = promo.strip().upper()
    if code and code not in PROMOCODES:
        raise ShopError(f"Неизвестный промокод: {promo}")
    discounted = apply_discount(subtotal, PROMOCODES.get(code, 0))
    delivery = Decimal("0.00") if discounted >= FREE_DELIVERY_FROM else DELIVERY_PRICE
    return {
        "items": lines,
        "subtotal": str(subtotal),
        "promo": code,
        "discount": str(subtotal - discounted),
        "delivery": str(delivery),
        "total": str(discounted + delivery),
    }
