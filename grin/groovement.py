# handles all Grin Movement i.e. GoTo and GoSub statements (Grin + Movement = Groovement!)

import sys
from grin.token import GrinToken, GrinTokenKind
from grin.grinditionals import Grinditionals

class Groovement:
    def __init__(self, state):
        self._state = state
        self._grinditionals = Grinditionals(self._state)

    def goto(self, target: GrinToken, val1 = None, op = None, val2 = None):
        try:
            if target.value() == 0:
                raise ValueError
            if val1 is None:
                if target.kind() == GrinTokenKind.LITERAL_INTEGER:
                    self._state.executing += target.value() - 1
                elif target.kind() == GrinTokenKind.LITERAL_STRING:
                    self._state.executing = self._state.labels[target.value()] - 1
                elif target.kind() == GrinTokenKind.IDENTIFIER and target.value() not in self._state.variables.keys():
                    raise ValueError
                elif target.kind() == GrinTokenKind.IDENTIFIER and type(self._state.variables[target.value()]) is int:
                    self._state.executing += self._state.variables[target.value()] - 1
                elif target.kind() == GrinTokenKind.IDENTIFIER and type(self._state.variables[target.value()]) is str:
                    self._state.executing = self._state.labels[self._state.variables[target.value()]] - 1
                else:
                    print('Invalid target type!')
                    sys.exit()
            else:
                if target.kind() == GrinTokenKind.LITERAL_INTEGER and self._grinditionals.grindition(val1, op, val2):
                    self._state.executing += target.value() - 1
                elif target.kind() == GrinTokenKind.LITERAL_STRING and self._grinditionals.grindition(val1, op, val2):
                    self._state.executing = self._state.labels[target.value()] - 1
                elif target.kind() == GrinTokenKind.IDENTIFIER and target.value() not in self._state.variables.keys():
                    raise ValueError
                elif target.kind() == GrinTokenKind.IDENTIFIER and type(self._state.variables[target.value()]) is int \
                        and self._grinditionals.grindition(val1, op, val2):
                    self._state.executing += self._state.variables[target.value()] - 1
                elif target.kind() == GrinTokenKind.IDENTIFIER and type(self._state.variables[target.value()]) is str \
                        and self._grinditionals.grindition(val1, op, val2):
                    self._state.executing = self._state.labels[self._state.variables[target.value()]] - 1
                else:
                    print('Invalid target type!')
                    sys.exit()
        except TypeError:
            print('Cannot compare those two types!')
            sys.exit()
        except KeyError:
            print('That label does not exist!')
            sys.exit()
        except ValueError:
            print('Cannot call GOTO on a target whose value is zero!')
            sys.exit()

    def gosub(self, target: GrinToken, val1 = None, op = None, val2 = None):
        try:
            if target.value() == 0:
                raise ValueError
            if val1 is None:
                self._state.gosubs.append(self._state.executing)
                if target.kind() == GrinTokenKind.LITERAL_INTEGER:
                    self._state.executing += target.value() - 1
                elif target.kind() == GrinTokenKind.LITERAL_STRING:
                    self._state.executing = self._state.labels[target.value()] - 1
                elif target.kind() == GrinTokenKind.IDENTIFIER and target.value() not in self._state.variables.keys():
                    raise ValueError
                elif target.kind() == GrinTokenKind.IDENTIFIER and type(self._state.variables[target.value()]) is int:
                    self._state.executing += self._state.variables[target.value()] - 1
                elif target.kind() == GrinTokenKind.IDENTIFIER and type(self._state.variables[target.value()]) is str:
                    self._state.executing = self._state.labels[self._state.variables[target.value()]] - 1
                else:
                    print('Invalid target type!')
                    sys.exit()
            else:
                if target.kind() == GrinTokenKind.LITERAL_INTEGER and self._grinditionals.grindition(val1, op, val2):
                    self._state.gosubs.append(self._state.executing)
                    self._state.executing += target.value() - 1
                elif target.kind() == GrinTokenKind.LITERAL_STRING and self._grinditionals.grindition(val1, op, val2):
                    self._state.gosubs.append(self._state.executing)
                    self._state.executing = self._state.labels[target.value()] - 1
                elif target.kind() == GrinTokenKind.IDENTIFIER and target.value() not in self._state.variables.keys():
                    raise ValueError
                elif target.kind() == GrinTokenKind.IDENTIFIER and type(self._state.variables[target.value()]) is int \
                        and self._grinditionals.grindition(val1, op, val2):
                    self._state.gosubs.append(self._state.executing)
                    self._state.executing += self._state.variables[target.value()] - 1
                elif target.kind() == GrinTokenKind.IDENTIFIER and type(self._state.variables[target.value()]) is str \
                        and self._grinditionals.grindition(val1, op, val2):
                    self._state.gosubs.append(self._state.executing)
                    self._state.executing = self._state.labels[self._state.variables[target.value()]] - 1
                else:
                    print('Invalid target type!')
                    sys.exit()
        except TypeError:
            print('Cannot compare those two types!')
            sys.exit()
        except KeyError:
            print('That label does not exist!')
            sys.exit()
        except ValueError:
            print('Cannot call GOSUB on a target whose value is zero!')
            sys.exit()
