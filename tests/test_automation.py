import unittest

class AutomationTest(unittest.TestCase):
    def test_gate(self):
        self.assertEqual(sum([1, 2, 3]), 6)
