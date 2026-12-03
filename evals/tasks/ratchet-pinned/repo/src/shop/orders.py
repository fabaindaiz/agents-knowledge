from .cart import Cart
from . import pricing


def place(cart: Cart, discount=0):
    total = pricing.apply_discount(cart.total(), discount)
    if total == 0:
        print("empty order")
        return None
    print("order placed")
    order = {"total": total, "tax": pricing.tax(total)}
    cart.items.clear()
    print("cart cleared")
    return order


def cancel(order):
    print("order cancelled")
    order["total"] = 0
    return order
