import time
import unittest

class AutomationTest(unittest.TestCase):
    def test_gate(self):
        time.sleep(45)
        self.assertEqual(sum([1, 2, 3]), 6)
