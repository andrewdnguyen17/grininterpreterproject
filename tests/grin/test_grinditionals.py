import unittest
from grin.grinditionals import *
from grin.state import GrinState
from grin.token import GrinToken, GrinTokenKind
from grin.location import GrinLocation


class TestGrinditionals(unittest.TestCase):
    def test_grindition_equal_with_direct_values(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '1',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.EQUAL, text = '=',
            location = GrinLocation(1, 2), value = None
        )
        y = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        self.assertEqual(obj.grindition(x, op, y), False)

    def test_grindition_not_equal_with_direct_values(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '1',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        y = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        self.assertEqual(obj.grindition(x, op, y), True)

    def test_grindition_less_than_with_direct_values(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '1',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.LESS_THAN, text = '<',
            location = GrinLocation(1, 2), value = None
        )
        y = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        self.assertEqual(obj.grindition(x, op, y), True)

    def test_grindition_less_than_or_equal_to_with_direct_values(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '1',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.LESS_THAN_OR_EQUAL, text = '<=',
            location = GrinLocation(1, 2), value = None
        )
        y = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        self.assertEqual(obj.grindition(x, op, y), True)

    def test_grindition_greater_than_with_direct_values(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '1',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.GREATER_THAN, text = '>',
            location = GrinLocation(1, 2), value = None
        )
        y = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        self.assertEqual(obj.grindition(x, op, y), False)

    def test_grindition_greater_than_or_equal_to_with_direct_values(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '1',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.GREATER_THAN_OR_EQUAL, text = '>=',
            location = GrinLocation(1, 2), value = None
        )
        y = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        self.assertEqual(obj.grindition(x, op, y), False)

    def test_grindition_equal_with_variables(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        op = GrinToken(
            kind = GrinTokenKind.EQUAL, text = '=',
            location = GrinLocation(1, 2), value = None
        )
        y = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'B',
            location = GrinLocation(1, 3), value = 'B'
        )
        obj._state.variables['A'] = 'The Grand Line'
        obj._state.variables['B'] = 'The Grand Line'
        self.assertEqual(obj.grindition(x, op, y), True)

    def test_grindition_with_identifers_that_are_not_defined(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        op = GrinToken(
            kind = GrinTokenKind.EQUAL, text = '=',
            location = GrinLocation(1, 2), value = None
        )
        y = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'B',
            location = GrinLocation(1, 3), value = 'B'
        )
        self.assertEqual(obj.grindition(x, op, y), True)
        self.assertEqual(obj._state.variables['A'], 0)

    def test_grindition_with_invalid_operator(self):
        obj = Grinditionals(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        op = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'C',
            location = GrinLocation(1, 2), value = 'C'
        )
        y = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'B',
            location = GrinLocation(1, 3), value = 'B'
        )
        with self.assertRaises(SystemExit):
            obj.grindition(x, op, y)

if __name__ == '__main__':
    unittest.main()
