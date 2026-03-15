from shapes.circle import Circle
from shapes.rectangle import Rectangle
from shapes.triangle import Triangle


def print_shape_info(shape):
    print(shape)
    print("Area:", round(shape.area(), 2))
    print("Perimeter:", round(shape.perimeter(), 2))
    print("-" * 30)


def main():
    circle = Circle(5)
    rectangle = Rectangle(4, 6)
    triangle = Triangle(3, 4, 5)

    print_shape_info(circle)
    print_shape_info(rectangle)
    print_shape_info(triangle)


if __name__ == "__main__":
    main()
