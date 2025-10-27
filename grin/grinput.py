# handles all Grin Input (GrInput!)
import sys
from grin.state import GrinState

class GrInput:
    def __init__(self, state: GrinState):
        self._state = state

    def innum(self, variable):
        user_input = input()
        try:
            self._state.variables[variable.value()] = int(user_input)
        except ValueError:
            try:
                self._state.variables[variable.value()] = float(user_input)
            except ValueError:
                print("Not a valid input! Terminating program.")
                sys.exit()

    def instr(self, variable):
        user_input = input()
        self._state.variables[variable.value()] = user_input
