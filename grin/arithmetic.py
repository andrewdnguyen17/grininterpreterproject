# handles all the arithmetic functionality of Grin.
import sys
from grin.state import GrinState
from grin.token import GrinTokenKind

class GrinArithmetic:
    def __init__(self, state: GrinState):
        self._state = state

    def add(self, x, y):
        try:
            if x.kind() == GrinTokenKind.IDENTIFIER and y.kind() == GrinTokenKind.IDENTIFIER:
                if x.value() not in self._state.variables.keys():
                    self._state.variables[x.value()] = 0
                if y.value() not in self._state.variables.keys():
                    self._state.variables[y.value()] = 0
                self._state.variables[x.value()] += self._state.variables[y.value()]
            elif x.value() not in self._state.variables.keys():
                self._state.variables[x.value()] = 0
                self._state.variables[x.value()] += y.value()
            else:
                self._state.variables[x.value()] += y.value()
        except TypeError:
            print("Can't add those two types together! Terminating program.")
            sys.exit()

    def sub(self, x, y):
        try:
            if x.kind() == GrinTokenKind.IDENTIFIER and y.kind() == GrinTokenKind.IDENTIFIER:
                if x.value() not in self._state.variables.keys():
                    self._state.variables[x.value()] = 0
                if y.value() not in self._state.variables.keys():
                    self._state.variables[y.value()] = 0
                self._state.variables[x.value()] -= self._state.variables[y.value()]
            elif x.value() not in self._state.variables.keys():
                self._state.variables[x.value()] = 0
                self._state.variables[x.value()] -= y.value()
            else:
                self._state.variables[x.value()] -= y.value()
        except TypeError:
            print("Can't subtract those two types together! Terminating program.")
            sys.exit()

    def mult(self, x, y):
        try:
            if x.kind() == GrinTokenKind.IDENTIFIER and y.kind() == GrinTokenKind.IDENTIFIER:
                if x.value() not in self._state.variables.keys():
                    self._state.variables[x.value()] = 0
                if y.value() not in self._state.variables.keys():
                    self._state.variables[y.value()] = 0
                if (type(self._state.variables[x.value()]) is str and self._state.variables[y.value()] < 0) or \
                    (type(self._state.variables[y.value()]) is str and self._state.variables[x.value()] < 0):
                    raise ValueError
                self._state.variables[x.value()] *= self._state.variables[y.value()]
            elif x.value() not in self._state.variables.keys():
                self._state.variables[x.value()] = 0
                self._state.variables[x.value()] *= y.value()
            else:
                if (type(self._state.variables[x.value()]) is str and y.value() < 0) or \
                    (type(y.value()) is str and self._state.variables[x.value()] < 0):
                    raise ValueError
                self._state.variables[x.value()] *= y.value()
        except TypeError:
            print("Can't multiply those two types together! Terminating program.")
            sys.exit()
        except ValueError:
            print("Cannot multiply string by a negative number! Terminating program.")
            sys.exit()

    def div(self, x, y):
        try:
            if x.kind() == GrinTokenKind.IDENTIFIER and y.kind() == GrinTokenKind.IDENTIFIER:
                if x.value() not in self._state.variables.keys():
                    self._state.variables[x.value()] = 0
                if y.value() not in self._state.variables.keys():
                    self._state.variables[y.value()] = 0
                if type(self._state.variables[x.value()]) is int and type(self._state.variables[y.value()]) is int:
                    self._state.variables[x.value()] //= self._state.variables[y.value()]
                else:
                    self._state.variables[x.value()] /= self._state.variables[y.value()]
            elif x.value() not in self._state.variables.keys():
                self._state.variables[x.value()] = 0
                self._state.variables[x.value()] /= y.value()
            else:
                if type(self._state.variables[x.value()]) is int and type(y.value()) is int:
                    self._state.variables[x.value()] //= y.value()
                else:
                    self._state.variables[x.value()] /= y.value()
        except TypeError:
            print("Can't divide those two types together! Terminating program.")
            sys.exit()
        except ZeroDivisionError:
            print("Can't divide by 0! Terminating program.")
            sys.exit()
