from math import pi
from shapes.shape import Shape


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return pi * self.radius * self.radius

    def perimeter(self):
        return 2 * pi * self.radius

    def __str__(self):
        return f"Circle(radius={self.radius})"
