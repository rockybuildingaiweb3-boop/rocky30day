import unittest
from day01 import paid_total, orders


class TestOrders(unittest.TestCase):
    def test_original(self):
        self.assertEqual(paid_total(orders), 2300)

    def test_empty(self):
        self.assertEqual(paid_total([]), 0)

    # Day 5: 再加三种边界。先故意改坏代码，观察测试能否发现问题。
