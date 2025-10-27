import unittest
import io
import sys
from grin.grinput import *
from grin.state import GrinState
from grin.token import GrinTokenKind, GrinToken
from grin.location import GrinLocation


class TestGrInput(unittest.TestCase):
    def test_innum_method_with_integer(self):
        obj = GrInput(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        input_data = io.StringIO('7')
        with input_data as sys.stdin:
            obj.innum(gt1)
        self.assertEqual(obj._state.variables['A'], 7)

    def test_innum_method_with_float(self):
        obj = GrInput(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        input_data = io.StringIO('7.5')
        with input_data as sys.stdin:
            obj.innum(gt1)
        self.assertEqual(obj._state.variables['A'], 7.5)

    def test_innum_method_with_string_returns_system_exit(self):
        obj = GrInput(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        input_data = io.StringIO('The Grand Line')
        with self.assertRaises(SystemExit):
            with input_data as sys.stdin:
                obj.innum(gt1)

    def test_instr_method_with_valid_string(self):
        obj = GrInput(GrinState())
        gt1 = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 1),
                        value = 'A')
        input_data = io.StringIO('The Grand Line')
        with input_data as sys.stdin:
            obj.instr(gt1)
        self.assertEqual(obj._state.variables['A'], 'The Grand Line')


if __name__ == '__main__':
    unittest.main()
