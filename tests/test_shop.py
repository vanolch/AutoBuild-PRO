import json
from decimal import Decimal

import pytest

from calculator import apply_discount
from main import main
from shop import CATALOG, ShopError, build_order


@pytest.mark.parametrize("percent,expected", [(0, "1000.00"), (10, "900.00"), (15, "850.00"), (100, "0.00")])
def test_discount(percent, expected):
    assert apply_discount(Decimal("1000"), percent) == Decimal(expected)


@pytest.mark.parametrize("amount,percent", [(-1, 0), (1, -1), (1, 101)])
def test_discount_invalid(amount, percent):
    with pytest.raises(ValueError):
        apply_discount(Decimal(amount), percent)


@pytest.mark.parametrize("promo", ["VIP15", "vip15", " Vip15 "])
def test_vip15(promo):
    assert build_order([("LAP-01", 1)], promo)["total"] == "297500.00"


@pytest.mark.parametrize("sku", list(CATALOG))
def test_stock_limit(sku):
    stock = CATALOG[sku].stock
    assert build_order([(sku, stock)])["items"][0]["quantity"] == stock
    with pytest.raises(ShopError):
        build_order([(sku, stock + 1)])


def test_duplicate_sku_is_summed():
    with pytest.raises(ShopError):
        build_order([("LAP-01", 3), ("lap-01", 2)])


@pytest.mark.parametrize("items,promo", [([], ""), ([("BAD", 1)], ""), ([("MOU-02", 0)], ""), ([("MOU-02", 1)], "NOPE")])
def test_invalid_order(items, promo):
    with pytest.raises(ShopError):
        build_order(items, promo)


@pytest.mark.parametrize(
    "items,promo,delivery",
    [
        ([("MOU-02", 1)], "", "2500.00"),
        ([("MON-04", 1)], "", "0.00"),
        ([("MON-04", 1)], "VIP15", "2500.00"),  # 90000 - 15% = 76500
        ([("MOU-02", 10), ("MOU-02", 1)], "", "0.00"),
    ],
)
def test_delivery(items, promo, delivery):
    assert build_order(items, promo)["delivery"] == delivery


def test_receipt_saved(tmp_path):
    assert main(["--sku", "HDP-05", "--quantity", "2", "--out", str(tmp_path)]) == 0
    receipt = json.loads(next(tmp_path.iterdir()).read_text(encoding="utf-8"))
    assert receipt["total"] == "38500.00"


def test_no_save(tmp_path):
    assert main(["--sku", "HDP-05", "--quantity", "2", "--no-save", "--out", str(tmp_path)]) == 0
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize("argv,code", [(["--catalog"], 0), (["--sku", "LAP-01"], 1), (["--sku", "HDP-05", "--quantity", "9"], 1)])
def test_cli(argv, code):
    assert main(argv) == code


@pytest.mark.parametrize("sku", list(CATALOG))
@pytest.mark.parametrize("quantity", [0, -1])
def test_non_positive_quantity(sku, quantity):
    with pytest.raises(ShopError):
        build_order([(sku, quantity)])
