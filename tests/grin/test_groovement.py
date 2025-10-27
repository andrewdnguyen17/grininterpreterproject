import unittest
from grin.groovement import *
from grin.state import GrinState
from grin.token import GrinToken, GrinTokenKind
from grin.location import GrinLocation

class TestGroovement(unittest.TestCase):
    def test_goto_function_with_just_target_integer(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '5',
            location = GrinLocation(1, 1), value = 5
        )
        obj.goto(x)
        self.assertEqual(obj._state.executing, 5)

    def test_goto_function_with_just_target_string(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.labels['A'] = 5
        obj.goto(x)
        self.assertEqual(obj._state.executing, 4)

    def test_goto_function_with_target_integer_and_conditional(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '5',
            location = GrinLocation(1, 1), value = 5
        )
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '1',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        obj.goto(x, i, op, j)
        self.assertEqual(obj._state.executing, 5)

    def test_goto_function_with_target_string_and_conditional(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.labels['A'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        obj.goto(x, i, op, j)
        self.assertEqual(obj._state.executing, 4)

    def test_goto_function_with_nonexistent_target_string_returns_system_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        with self.assertRaises(SystemExit):
            obj.goto(x, i, op, j)

    def test_goto_function_with_non_valid_comparisons_returns_system_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.labels['A'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.LESS_THAN_OR_EQUAL, text = '<=',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"Hello"',
            location = GrinLocation(1, 3), value = 'Hello'
        )
        with self.assertRaises(SystemExit):
            obj.goto(x, i, op, j)

    def test_goto_function_with_just_target_integer_whose_value_is_zero_returns_sys_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '0',
            location = GrinLocation(1, 1), value = 0
        )
        with self.assertRaises(SystemExit):
            obj.goto(x)

    def test_goto_function_with_invalid_target_returns_sys_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        with self.assertRaises(SystemExit):
            obj.goto(x)

    def test_goto_function_with_invalid_target_and_condition_returns_sys_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.labels['A'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.LESS_THAN_OR_EQUAL, text = '<=',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        with self.assertRaises(SystemExit):
            obj.goto(x, i, op, j)

    # Test GOSUB Statement:
    def test_gosub_function_with_just_target_integer(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '5',
            location = GrinLocation(1, 1), value = 5
        )
        obj.gosub(x)
        self.assertEqual(obj._state.executing, 5)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_function_with_just_target_string(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.labels['A'] = 5
        obj.gosub(x)
        self.assertEqual(obj._state.executing, 4)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_function_with_target_integer_and_conditional(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '5',
            location = GrinLocation(1, 1), value = 5
        )
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '1',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        obj.gosub(x, i, op, j)
        self.assertEqual(obj._state.executing, 5)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_function_with_target_string_and_conditional(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.labels['A'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        obj.gosub(x, i, op, j)
        self.assertEqual(obj._state.executing, 4)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_function_with_nonexistent_target_string_returns_system_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        self.assertEqual(obj._state.gosubs, [])
        with self.assertRaises(SystemExit):
            obj.gosub(x, i, op, j)

    def test_gosub_function_with_non_valid_comparisons_returns_system_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.labels['A'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.LESS_THAN_OR_EQUAL, text = '<=',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_STRING, text = '"Hello"',
            location = GrinLocation(1, 3), value = 'Hello'
        )
        self.assertEqual(obj._state.gosubs, [])
        with self.assertRaises(SystemExit):
            obj.gosub(x, i, op, j)

    def test_gosub_function_with_just_target_integer_whose_value_is_zero_returns_sys_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '0',
            location = GrinLocation(1, 1), value = 0
        )
        with self.assertRaises(SystemExit):
            obj.gosub(x)

    def test_gosub_function_with_invalid_target_returns_sys_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        with self.assertRaises(SystemExit):
            obj.gosub(x)

    def test_gosub_function_with_invalid_target_and_condition_returns_sys_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.labels['A'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.LESS_THAN_OR_EQUAL, text = '<=',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        with self.assertRaises(SystemExit):
            obj.gosub(x, i, op, j)

    def test_goto_with_identifier(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.variables['A'] = 5
        obj.goto(x)
        self.assertEqual(obj._state.executing, 5)

    def test_goto_with_identifier_that_is_unassigned_returns_system_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        with self.assertRaises(SystemExit):
            obj.goto(x)

    def test_goto_with_identifier_and_conditional(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.variables['A'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        obj.goto(x, i, op, j)
        self.assertEqual(obj._state.executing, 5)

    def test_goto_with_identifier_that_points_to_a_label(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.variables['A'] = "MYLABEL"
        obj._state.labels['MYLABEL'] = 5
        obj.goto(x)
        self.assertEqual(obj._state.executing, 4)

    def test_goto_with_identifier_that_points_to_a_label_and_has_condition(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.variables['A'] = "MYLABEL"
        obj._state.labels['MYLABEL'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        obj.goto(x, i, op, j)
        self.assertEqual(obj._state.executing, 4)

    def test_goto_with_insufficient_value(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.DOT, text = '.',
            location = GrinLocation(1, 1), value = '.'
        )
        with self.assertRaises(SystemExit):
            obj.goto(x)

    def test_goto_with_insufficient_value_and_condition(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.DOT, text = '.',
            location = GrinLocation(1, 1), value = '.'
        )
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        with self.assertRaises(SystemExit):
            obj.goto(x, i, op, j)

    # Start of testing gosub extra lines
    def test_gosub_with_identifier(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.variables['A'] = 5
        obj.gosub(x)
        self.assertEqual(obj._state.executing, 5)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_with_identifier_that_is_unassigned_returns_system_exit(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = 'A',
            location = GrinLocation(1, 1), value = 'A'
        )
        with self.assertRaises(SystemExit):
            obj.gosub(x)

    def test_gosub_with_identifier_and_conditional(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.variables['A'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        obj.gosub(x, i, op, j)
        self.assertEqual(obj._state.executing, 5)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_with_identifier_that_points_to_a_label(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.variables['A'] = "MYLABEL"
        obj._state.labels['MYLABEL'] = 5
        obj.gosub(x)
        self.assertEqual(obj._state.executing, 4)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_with_identifier_that_points_to_a_label_and_has_condition(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.IDENTIFIER, text = '"A"',
            location = GrinLocation(1, 1), value = 'A'
        )
        obj._state.variables['A'] = "MYLABEL"
        obj._state.labels['MYLABEL'] = 5
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        obj.gosub(x, i, op, j)
        self.assertEqual(obj._state.executing, 4)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_with_insufficient_value(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.DOT, text = '.',
            location = GrinLocation(1, 1), value = '.'
        )
        with self.assertRaises(SystemExit):
            obj.gosub(x)

    def test_gosub_with_insufficient_value_and_condition(self):
        obj = Groovement(GrinState())
        x = GrinToken(
            kind = GrinTokenKind.DOT, text = '.',
            location = GrinLocation(1, 1), value = '.'
        )
        i = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '2',
            location = GrinLocation(1, 1), value = 1
        )
        op = GrinToken(
            kind = GrinTokenKind.NOT_EQUAL, text = '<>',
            location = GrinLocation(1, 2), value = None
        )
        j = GrinToken(
            kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
            location = GrinLocation(1, 3), value = 3
        )
        with self.assertRaises(SystemExit):
            obj.gosub(x, i, op, j)

if __name__ == '__main__':
    unittest.main()
