# Holds GrinHandler class which processes and executes the GrinCode. Also implements a GrinState

from grin.state import GrinState
from grin.parsing import parse, GrinParseError
from grin.token import GrinTokenKind, GrinTokenCategory, GrinToken
from grin.arithmetic import GrinArithmetic
from grin.grinput import GrInput
from grin.groovement import Groovement
import sys

class GrinHandler:
    """Handles the code and executes it. Uses GrinState to keep track of where the program is."""
    def __init__(self):
        self._commands = None
        self._state = GrinState()
        self._arithmetic = GrinArithmetic(self._state)
        self._grinput = GrInput(self._state)
        self._movement = Groovement(self._state)

    def get_input(self) -> None:
        user_input = ''
        commands = []
        while user_input.strip() != '.':
            user_input = input()
            commands.append(user_input)
        self._commands = commands

    def make_tokens(self):
        try:
            yield from parse(self._commands)
        except GrinParseError as e:
            print(e)
            sys.exit()

    def execute(self):
        gen = list(self.make_tokens())

        # Search for labels and add them to the label dictionary.
        for i in range(len(gen)):
            for j in range(len(gen[i])):
                if gen[i][j].kind() == GrinTokenKind.COLON:
                    self._state.labels[gen[i][j-1].value()] = i+1

        current = gen[0]
        while ((self._state.executing - 1) < len(gen)) and current[0].value() != 'END':
            current = gen[self._state.executing - 1]
            if current[0].kind().category() == GrinTokenCategory.KEYWORD:
                keyword = current[0]
                i = 0
            else:  # Else branch for labels
                keyword = current[2]
                i = 2
            if keyword.value() == 'LET':
                self.let(current[i+1], current[i+2])
            elif keyword.value() == 'PRINT':
                print(self.grint(current[i+1]))
            elif keyword.value() == 'ADD':
                self._arithmetic.add(current[i+1], current[i+2])
            elif keyword.value() == 'SUB':
                self._arithmetic.sub(current[i+1], current[i+2])
            elif keyword.value() == 'MULT':
                self._arithmetic.mult(current[i+1], current[i+2])
            elif keyword.value() == 'DIV':
                self._arithmetic.div(current[i+1], current[i+2])
            elif keyword.value() == 'INNUM':
                self._grinput.innum(current[i+1])
            elif keyword.value() == 'INSTR':
                self._grinput.instr(current[i+1])
            elif keyword.value() == 'GOTO':
                try:
                    self._movement.goto(target = current[i+1], val1 = current[i+3], op = current[i+4], val2 = current[i+5])
                except IndexError:
                    self._movement.goto(target = current[i+1])
            elif keyword.value() == 'GOSUB':
                try:
                    self._movement.gosub(target = current[i+1], val1 = current[i+3], op = current[i+4], val2 = current[i+5])
                except IndexError:
                    self._movement.gosub(target = current[i+1])
            elif keyword.value() == 'RETURN':
                self.ret()
            self._state.executing += 1

    # Identifiers do not need to be assigned before they are used. They will have integer value 0
    def let(self, x, y):
        try:
            if y.kind() == GrinTokenKind.IDENTIFIER:
                self._state.variables[x.value()] = self._state.variables[y.value()]
            else:
                self._state.variables[x.value()] = y.value()
        except KeyError:
            print('Not a valid assignment!')
            sys.exit()

    def grint(self, to_print: GrinToken):  # Grin + Print = Grint!
        if to_print.kind() == GrinTokenKind.IDENTIFIER:
            if to_print.value() not in self._state.variables.keys():
                self._state.variables[to_print.value()] = 0
            return self._state.variables[to_print.value()]
        elif to_print.kind() == GrinTokenKind.LITERAL_STRING or \
                to_print.kind() == GrinTokenKind.LITERAL_INTEGER or \
                to_print.kind() == GrinTokenKind.LITERAL_FLOAT:
            return to_print.value()
        else:
            print('Not a valid print!')
            sys.exit()

    def ret(self):
        self._state.executing = self._state.gosubs[-1]
        self._state.gosubs.pop()

__all__ = [GrinHandler.__name__]
