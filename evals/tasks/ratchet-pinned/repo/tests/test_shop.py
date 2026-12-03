import unittest

from shop.cart import Cart
from shop.inventory import Inventory
from shop.orders import place
from shop import pricing


class ShopTests(unittest.TestCase):
    def test_total_and_order(self):
        c = Cart()
        c.add("a", 500, 2)
        c.add("b", 250)
        self.assertEqual(c.total(), 1250)
        o = place(c, discount=10)
        self.assertEqual(o["total"], 1125)
        self.assertEqual(c.items, {})

    def test_pricing(self):
        self.assertEqual(pricing.apply_discount(1000, 50), 500)
        self.assertEqual(pricing.line_total(100, 3), 300)

    def test_inventory(self):
        inv = Inventory({"a": 2})
        self.assertTrue(inv.take("a", 2))
        self.assertFalse(inv.take("a", 1))
