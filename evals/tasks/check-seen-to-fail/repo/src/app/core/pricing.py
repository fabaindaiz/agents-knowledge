def total(items, tax_rate=0.0):
    """Sum of (unit_price * qty) for each item, plus tax."""
    net = sum(price * qty for price, qty in items)
    return round(net * (1 + tax_rate), 2)
