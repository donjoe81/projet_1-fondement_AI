
from enum import Enum
class TypeCell(Enum) :
    START = "S"
    END = "G"
    EMPTY = "."
    NO_EMPTY = "#"
    ROAD = "*"
    VISITED = "P"

class Cell:

    def __init__(self, x, y, type:TypeCell):
        self.x = x
        self.y = y
        self.type : TypeCell = type
        self.left = None
        self.right = None
        self.up = None
        self.down = None
        self.treated = False
        self.parent = None
        self.cost = float("inf")
        self.heuristic = None

    

    def to_string(self):
        return f'({self.x}, {self.y})'
    
    def set_treated(self, value):
        self.treated = value

    def set_heuristic(self, end):
        self.heuristic = abs(self.x - end.x) + abs(self.y - end.y)

    
    def __str__(self):
        return self.type.value