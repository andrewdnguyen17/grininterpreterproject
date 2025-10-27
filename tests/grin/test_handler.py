import unittest
import io
import sys
from contextlib import redirect_stdout
from grin.handler import *
from grin.token import GrinTokenKind, GrinToken
from grin.location import GrinLocation

class TestGrinHandler(unittest.TestCase):
    def test_making_tokens_returns_correct_type(self):
        obj = GrinHandler()
        obj._commands = ['LET A 1', 'PRINT A']
        x = obj.make_tokens()
        self.assertEqual(type(x.__next__()[0]), GrinToken)

    def test_let_variable_identifier(self):
        obj = GrinHandler()
        obj._commands = ['LET A 3']
        obj.execute()
        self.assertEqual(obj._state.variables['A'], 3)

    def test_let_variable_with_copy_of_another_returns_correct_information(self):
        obj = GrinHandler()
        obj._commands = ['LET A 3', 'LET B A']
        obj.execute()
        self.assertEqual(obj._state.variables['B'], 3)

    def test_let_variable_with_another_variable_that_does_not_exist_returns_error(self):
        obj = GrinHandler()
        obj._commands = ['LET A B']
        with self.assertRaises(SystemExit):
            obj.execute()

    def test_grint_function_prints_0_when_given_unassigned_variable(self):
        obj = GrinHandler()
        obj._commands = ['PRINT X']
        f = io.StringIO()
        with redirect_stdout(f):
            obj.execute()
        output = f.getvalue().strip()
        self.assertEqual(output, '0')

    def test_grint_function_returns_correct_information(self):
        obj = GrinHandler()
        g = GrinToken(kind = GrinTokenKind.IDENTIFIER, text = 'A', location = GrinLocation(1, 2), value = 'A')
        obj._state.variables['A'] = 3
        l = GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"Literal"', location = GrinLocation(1, 3), value = "Literal")
        self.assertEqual(obj.grint(g), 3)
        self.assertEqual(obj.grint(l), 'Literal')

    def test_grint_function_without_literal(self):
        obj = GrinHandler()
        l = GrinToken(kind = GrinTokenKind.RETURN, text = 'RETURN',
                      location = GrinLocation(1, 3), value = 'RETURN')
        with self.assertRaises(SystemExit):
            obj.grint(l)

    def test_end_keyword_does_nothing(self):
        obj = GrinHandler()
        obj._commands = ['END']
        self.assertEqual(obj._state.variables, {})

    def test_get_input_function_does_correct_functionality(self):
        obj = GrinHandler()
        input_data = io.StringIO('LET A 3\nLET B 4\nPRINT A\n.')
        with input_data as sys.stdin:
            obj.get_input()
        self.assertEqual(obj._commands, ['LET A 3', 'LET B 4', 'PRINT A', '.'])

    def test_make_tokens_returns_parse_error(self):
        obj = GrinHandler()
        obj._commands = ['LET A Five Five Five Five Five']
        with self.assertRaises(SystemExit):
            obj.execute()

    def test_labels_are_added_correctly(self):
        obj = GrinHandler()
        obj._commands = ['START: LET A 3']
        obj.execute()
        self.assertEqual(obj._state.labels['START'], 1)

    def test_add_statement_returns_correct_info(self):
        obj = GrinHandler()
        obj._commands = ['ADD A 3']
        obj.execute()
        self.assertEqual(obj._state.variables['A'], 3)

    def test_sub_statement_returns_correct_info(self):
        obj = GrinHandler()
        obj._commands = ['SUB A 3']
        obj.execute()
        self.assertEqual(obj._state.variables['A'], -3)

    def test_mult_statement_returns_correct_info(self):
        obj = GrinHandler()
        obj._commands = ['MULT A 3']
        obj.execute()
        self.assertEqual(obj._state.variables['A'], 0)

    def test_div_statement_returns_correct_info(self):
        obj = GrinHandler()
        obj._commands = ['DIV A 3']
        obj.execute()
        self.assertEqual(obj._state.variables['A'], 0)

    def test_innum_statement_returns_correct_info(self):
        obj = GrinHandler()
        obj._commands = ['INNUM A']
        input_data = io.StringIO('3')
        with input_data as sys.stdin:
            obj.execute()
        self.assertEqual(obj._state.variables['A'], 3)

    def test_instr_statement_returns_correct_info(self):
        obj = GrinHandler()
        obj._commands = ['INSTR A']
        input_data = io.StringIO('The Grand Line')
        with input_data as sys.stdin:
            obj.execute()
        self.assertEqual(obj._state.variables['A'], 'The Grand Line')

    def test_goto_statement_with_no_condition(self):
        obj = GrinHandler()
        obj._commands = ['GOTO 3']
        obj.execute()
        self.assertEqual(obj._state.executing, 4)

    def test_goto_statement_with_condition(self):
        obj = GrinHandler()
        obj._commands = ['GOTO 3 IF A = 0']
        obj.execute()
        self.assertEqual(obj._state.executing, 4)

    def test_gosub_statement_with_no_condition(self):
        obj = GrinHandler()
        obj._commands = ['GOSUB 3']
        obj.execute()
        self.assertEqual(obj._state.executing, 4)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_gosub_statement_with_condition(self):
        obj = GrinHandler()
        obj._commands = ['GOSUB 3 IF A = 0']
        obj.execute()
        self.assertEqual(obj._state.executing, 4)
        self.assertEqual(obj._state.gosubs[0], 1)

    def test_the_return_keyword_in_grin(self):
        obj = GrinHandler()
        obj._state.gosubs.append(17)
        obj._commands = ['RETURN']
        obj.execute()
        self.assertEqual(obj._state.executing, 18)

if __name__ == '__main__':
    unittest.main()
