class Inventory:
    def __init__(self, stock=None):
        self.stock = dict(stock or {})

    def take(self, sku, qty):
        if self.stock.get(sku, 0) < qty:
            print("out of stock")
            return False
        self.stock[sku] -= qty
        return True
