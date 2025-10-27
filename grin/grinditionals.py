# Deals with all of the Grin Conditionals (Grin + Conditionals = Grinditionals!)

from grin.token import GrinTokenKind
import sys

class Grinditionals:
    def __init__(self, state):
        self._state = state
    # Remember that variables are 0 before assignment. So, if not assigned the x value shall be 0.
    def grindition(self, val1, op, val2):
        if val1.kind() == GrinTokenKind.IDENTIFIER:
            if val1.value() not in self._state.variables.keys():
                self._state.variables[val1.value()] = 0
            x = self._state.variables[val1.value()]
        else:
            x = val1.value()

        if val2.kind() == GrinTokenKind.IDENTIFIER:
            if val2.value() not in self._state.variables.keys():
                self._state.variables[val2.value()] = 0
            y = self._state.variables[val2.value()]
        else:
            y = val2.value()

        if op.kind() == GrinTokenKind.NOT_EQUAL:
            return x != y
        elif op.kind() == GrinTokenKind.EQUAL:
            return x == y
        elif op.kind() == GrinTokenKind.LESS_THAN:
            return x < y
        elif op.kind() == GrinTokenKind.LESS_THAN_OR_EQUAL:
            return x <= y
        elif op.kind() == GrinTokenKind.GREATER_THAN:
            return x > y
        elif op.kind() == GrinTokenKind.GREATER_THAN_OR_EQUAL:
            return x >= y
        else:
            print("Not a valid operator!")
            sys.exit()
