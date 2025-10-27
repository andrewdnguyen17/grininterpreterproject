import unittest
from grin.state import *


class TestGrinState(unittest.TestCase):
    def test_initialization_of_grin_state(self):
        obj = GrinState()
        self.assertEqual(obj.executing, 1)
        self.assertEqual(obj.labels, {})
        self.assertEqual(obj.variables, {})
        self.assertEqual(obj.gosubs, [])


if __name__ == '__main__':
    unittest.main()
