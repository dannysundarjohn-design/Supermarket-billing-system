"""Supermarket Billing System - simple receipt edition."""

from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

W, NW = 60, 24


def inr(v: Decimal) -> str:
    """Format as Indian currency, e.g. ₹12,34,567.50"""
    whole, frac = f"{v.quantize(Decimal('0.01'), ROUND_HALF_UP):.2f}".split(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = [head[max(0, i - 2):i] for i in range(len(head), 0, -2)][::-1]
        whole = ",".join(parts + [tail])
    return f"₹{whole}.{frac}"


def ask(prompt, cast, ok, err):
    while True:
        try:
            v = cast(input(prompt).replace(",", "").strip())
            if ok(v):
                return v
            print(err)
        except (ValueError, InvalidOperation):
            print("  Enter a valid number.")


def main():
    print("=" * W, "SUPERMARKET BILLING SYSTEM".center(W), "=" * W, sep="\n")
    products = {}
    while True:
        name = input("\nEnter product name (or 'done'): ").strip()
        if name.lower() == "done":
            break
        if not name:
            print("  Product name cannot be empty!")
            continue
        qty = ask("Enter quantity: ", int, lambda v: v > 0, "  Quantity must be greater than 0.")
        price = ask("Enter price per item (₹): ", Decimal,
                    lambda v: v.is_finite() and v >= 0, "  Price cannot be negative.")
        item = products.setdefault((name.casefold(), price), {"name": name, "qty": 0, "price": price})
        item["qty"] += qty

    if not products:
        return print("\nNo items entered. Goodbye!")

    bar, thin = "=" * W, "-" * W
    print(f"\n{bar}\n{'CUSTOMER RECEIPT'.center(W)}\n{bar}")
    print(f"Date: {datetime.now():%d-%b-%Y  %I:%M %p}\n{thin}")
    print(f"{'Product':<{NW}}{'Qty':>5}{'Price':>14}{'Amount':>17}\n{thin}")
    total = Decimal(0)
    for i in products.values():
        sub = i["qty"] * i["price"]
        total += sub
        n = i["name"] if len(i["name"]) <= NW else i["name"][:NW - 1] + "…"
        print(f"{n:<{NW}}{i['qty']:>5}{inr(i['price']):>14}{inr(sub):>17}")
    print(f"{thin}\n{'GRAND TOTAL':<{W - 17}}{inr(total):>17}\n{bar}")
    print(f"{'THANK YOU! VISIT AGAIN'.center(W)}\n{bar}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nBilling cancelled. Goodbye!")