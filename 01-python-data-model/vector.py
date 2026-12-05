# Simplistic class implementing special method to emulate numeric 
# types, representing its string, boolean value
import math

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __bool__(self):
        # here `x or y` returns either x or y, not True/False
        # Hence invoking bool(x)
        return bool(x or y)

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __add__(self, other):
        # demonstrating infix operator behaviour, where we
        # return new object without altering its operands
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        # Warning: This allows multiplying a Vector by a scalar
        # not vice a versa.
        return Vector(self.x * scalar, self.y * scalar)