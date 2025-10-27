# Holds the GrinState Class

class GrinState:
    """Keeps track of the program state, which consists of the current statement running,
    the line numbers of any labels, the values of any variables, and the line numbers being
    remembered through GOSUB statements"""

    def __init__(self):
        self.executing = 1  # Should be a Integer
        self.labels = {} # Keys: Identifier for the label, Value: Line number according to executing
        self.variables = {}  # Key is the name, value is the stored value
        self.gosubs = []  # List of gosub statements.

__all__ = [GrinState.__name__]
