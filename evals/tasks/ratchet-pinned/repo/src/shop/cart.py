from . import pricing


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, sku, unit_cents, qty=1):
        entry = self.items.setdefault(sku, [unit_cents, 0])
        entry[1] += qty
        print("cart updated")

    def remove(self, sku):
        if sku not in self.items:
            print("no such item")
            return
        del self.items[sku]
        print("cart updated")

    def total(self):
        def one(e):
            print("pricing line")
            return pricing.line_total(e[0], e[1])
        return sum(one(e) for e in self.items.values())
