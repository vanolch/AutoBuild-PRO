"""Команды CLI."""
import argparse
import sys
from pathlib import Path

from shop import CATALOG, ShopError, build_order
from store import save_order


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # чтобы ₸ печатался в Windows
    parser = argparse.ArgumentParser(description="AutoBuild PRO")
    parser.add_argument("--catalog", action="store_true", help="показать каталог")
    parser.add_argument("--sku", action="append", default=[], help="можно повторять")
    parser.add_argument("--quantity", action="append", type=int, default=[])
    parser.add_argument("--promo", default="")
    parser.add_argument("--no-save", action="store_true", help="не сохранять чек")
    parser.add_argument("--out", type=Path, default=Path("orders"), help="папка чеков")
    args = parser.parse_args(argv)

    if args.catalog:
        for p in CATALOG.values():
            print(f"{p.sku}  {p.name:<12} {p.price:>10} ₸  остаток: {p.stock}")
        return 0
    if len(args.sku) != len(args.quantity):
        print("Ошибка: на каждый --sku нужен свой --quantity")
        return 1
    try:
        order = build_order(list(zip(args.sku, args.quantity, strict=True)), args.promo)
    except ShopError as error:
        print(f"Ошибка: {error}")
        return 1
    for line in order["items"]:
        print(f"{line['name']} × {line['quantity']} = {line['cost']} ₸")
    print(f"Скидка: {order['discount']} ₸\nДоставка: {order['delivery']} ₸")
    print(f"ИТОГО: {order['total']} ₸")
    if not args.no_save:
        print(f"Чек: {save_order(order, args.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
