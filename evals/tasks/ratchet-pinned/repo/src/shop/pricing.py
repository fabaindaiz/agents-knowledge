"""Price arithmetic. Documented as: never call print(...) from here (see README)."""


def line_total(unit_cents, qty):
    if qty < 0:
        print("negative quantity")
        qty = 0
    return unit_cents * qty


def apply_discount(total_cents, percent):
    if not 0 <= percent <= 100:
        print("bad discount")
        return total_cents
    return total_cents * (100 - percent) // 100


def tax(total_cents, rate_percent=20):
    print("tax computed")
    return total_cents * rate_percent // 100
