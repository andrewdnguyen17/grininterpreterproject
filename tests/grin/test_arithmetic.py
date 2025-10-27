import unittest
from grin.arithmetic import *
from grin.token import GrinTokenKind, GrinToken
from grin.location import GrinLocation

class TestGrinArithmetic(unittest.TestCase):
    # Test Adding
    def test_adding_variable_with_variable_when_both_are_integers(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2), value = 'B')
        obj._state.variables['A'] = 3
        obj._state.variables['B'] = 3
        obj.add(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 6)

    def test_adding_variable_with_integer_literal(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '3', location = GrinLocation(1, 2), value = 3)
        obj._state.variables['A'] = 3
        obj.add(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 6)

    def test_adding_variable_with_variable_when_both_are_strings(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 'One'
        obj._state.variables['B'] = ' Piece'
        obj.add(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 'One Piece')

    def test_adding_variable_with_string_literal(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '" Line"', location = GrinLocation(1, 2), value = ' Line')
        obj._state.variables['A'] = "Grand"
        obj.add(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 'Grand Line')

    def test_adding_with_incorrect_types_does_not_raise_python_traceback_and_exits_the_program(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
                        location = GrinLocation(1, 2), value = 3)
        obj._state.variables['A'] = "Grand"
        with self.assertRaises(SystemExit):
            obj.add(gt1, gt2)

    def test_adding_unassigned_variable_assigns_that_value_if_that_value_is_an_integer(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '3',
                        location = GrinLocation(1, 2), value = 3)
        obj.add(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 3)

    def test_adding_unassigned_variable_that_is_a_string_returns_type_error(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '" Line"',
                        location = GrinLocation(1, 2), value = ' Line')
        with self.assertRaises(SystemExit):
            obj.add(gt1, gt2)

    # Test subtracting
    def test_subtracting_variable_with_variable_when_both_are_integers(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2), value = 'B')
        obj._state.variables['A'] = 3
        obj._state.variables['B'] = 3
        obj.sub(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 0)

    def test_subtracting_variable_with_integer_literal(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '3', location = GrinLocation(1, 2), value = 3)
        obj._state.variables['A'] = 3
        obj.sub(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 0)

    def test_subtracting_float_with_float_returns_float(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 1.4
        obj._state.variables['B'] = 1.2
        obj.sub(gt1, gt2)
        self.assertAlmostEqual(obj._state.variables['A'], 0.2)

    def test_subtracting_integer_with_float_returns_float(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 2
        obj._state.variables['B'] = 1.2
        obj.sub(gt1, gt2)
        self.assertAlmostEqual(obj._state.variables['A'], 0.8)

    def test_subtracting_float_with_integer_returns_float(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 1.5
        obj._state.variables['B'] = 2
        obj.sub(gt1, gt2)
        self.assertAlmostEqual(obj._state.variables['A'], -0.5)

    def test_subtracting_with_invalid_types_returns_system_exit(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 'The Grand Line'
        obj._state.variables['B'] = 3
        with self.assertRaises(SystemExit):
            obj.sub(gt1, gt2)

    def test_subtracting_with_unassigned_variable_returns_correct_information(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '3', location = GrinLocation(1, 2),
                        value = 3)
        obj.sub(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], -3)

    # Test Multiplication
    def test_multiplying_variable_with_variable_when_both_are_integers(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2), value = 'B')
        obj._state.variables['A'] = 3
        obj._state.variables['B'] = 3
        obj.mult(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 9)

    def test_multiplying_variable_with_integer_literal(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '3', location = GrinLocation(1, 2), value = 3)
        obj._state.variables['A'] = 3
        obj.mult(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 9)

    def test_multiplying_variable_with_variable_when_one_is_string(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 'WHITEBEARD'
        obj._state.variables['B'] = 3
        obj.mult(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 'WHITEBEARDWHITEBEARDWHITEBEARD')

    def test_multiplying_variable_with_string_literal(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '" Line"', location = GrinLocation(1, 2), value = 'WHITEBEARD')
        obj._state.variables['A'] = 3
        obj.mult(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 'WHITEBEARDWHITEBEARDWHITEBEARD')

    def test_multiplying_with_incorrect_types_does_not_raise_python_traceback_and_exits_the_program(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '" Line"',
                        location = GrinLocation(1, 2), value = " Line")
        obj._state.variables['A'] = "Grand"
        with self.assertRaises(SystemExit):
            obj.mult(gt1, gt2)

    def test_multiplying_unassigned_variable_returns_0(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '3',
                        location = GrinLocation(1, 2), value = 3)
        obj.mult(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 0)

    def test_multiplying_negative_int_with_string_returns_value_error_which_terminates_program(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        obj._state.variables['A'] = "The Grand Line"
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '-3',
                        location = GrinLocation(1, 2), value = -3)
        with self.assertRaises(SystemExit):
            obj.mult(gt1, gt2)

    def test_multiplying_negative_int_with_string_returns_value_error_which_terminates_program_both_identifiers(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        obj._state.variables['A'] = "The Grand Line"
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B',
                        location = GrinLocation(1, 2), value = 'B')
        obj._state.variables['B'] = -3
        with self.assertRaises(SystemExit):
            obj.mult(gt1, gt2)

    # Test Division
    def test_dividing_variable_with_variable_when_both_are_integers(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 12
        obj._state.variables['B'] = 3
        obj.div(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 4)

    def test_dividing_variable_with_integer_literal(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '3', location = GrinLocation(1, 2),
                        value = 3)
        obj._state.variables['A'] = 12
        obj.div(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 4)

    def test_dividing_float_with_float_returns_float(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 3.0
        obj._state.variables['B'] = 1.5
        obj.div(gt1, gt2)
        self.assertAlmostEqual(obj._state.variables['A'], 2.0)

    def test_dividing_integer_with_float_returns_float(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 4
        obj._state.variables['B'] = 2.0
        obj.div(gt1, gt2)
        self.assertAlmostEqual(obj._state.variables['A'], 2.0)

    def test_dividing_float_with_integer_returns_float(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 4.0
        obj._state.variables['B'] = 2
        obj.sub(gt1, gt2)
        self.assertAlmostEqual(obj._state.variables['A'], 2.0)

    def test_dividing_with_invalid_types_returns_system_exit(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2),
                        value = 'B')
        obj._state.variables['A'] = 'The Grand Line'
        obj._state.variables['B'] = 3
        with self.assertRaises(SystemExit):
            obj.div(gt1, gt2)

    def test_div_with_unassigned_variable_returns_correct_information(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = '3', location = GrinLocation(1, 2),
                        value = 3)
        obj.div(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 0)

    def test_dividing_variable_with_float_literal(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_FLOAT, text = '3', location = GrinLocation(1, 2),
                        value = 3.0)
        obj._state.variables['A'] = 12
        obj.div(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 4.0)

    def test_dividing_variable_with_float_literal_zero_division_error_returns_system_exit(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.LITERAL_FLOAT, text = '3', location = GrinLocation(1, 2),
                        value = 0)
        obj._state.variables['A'] = 12
        with self.assertRaises(SystemExit):
            obj.div(gt1, gt2)

    # Test when both are identifiers and are 0
    def test_adding_variable_with_variable_when_both_are_unassigned(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2), value = 'B')
        obj.add(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 0)

    def test_subtracting_variable_with_variable_when_both_are_unassigned(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2), value = 'B')
        obj.sub(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 0)

    def test_multiplying_variable_with_variable_when_both_are_unassigned(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2), value = 'B')
        obj.mult(gt1, gt2)
        self.assertEqual(obj._state.variables['A'], 0)

    def test_dividing_variable_with_variable_when_both_are_unassigned(self):
        obj = GrinArithmetic(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1), value = 'A')
        gt2 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'B', location = GrinLocation(1, 2), value = 'B')
        with self.assertRaises(SystemExit):
            obj.div(gt1, gt2)

if __name__ == '__main__':
    unittest.main()
