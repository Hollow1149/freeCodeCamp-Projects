from math import sqrt
from typing import override


class Rectangle:
    def __init__(self, width: int, height: int) -> None:
        self.width: int = width
        self.height: int = height

    @override
    def __str__(self) -> str:
        return f"Rectangle(width={self.width}, height={self.height})"

    def set_width(self, width: int):
        self.width = width

    def set_height(self, height: int):
        self.height = height

    def get_area(self) -> int:
        return self.width * self.height

    def get_perimeter(self) -> int:
        return 2 * (self.width + self.height)

    def get_diagonal(self) -> float:
        return sqrt(self.width**2 + self.height**2)

    def get_picture(self) -> str:

        if self.width > 50 or self.height > 50:
            return "Too big for picture."

        picture: str = ""

        picture += (("*" * self.width) + "\n") * self.height

        return picture

    def get_amount_inside(self, other_shape: "Rectangle | Square"):
        return int(self.get_area() / other_shape.get_area())


class Square(Rectangle):
    def __init__(self, side: int) -> None:
        super().__init__(side, side)

    @override
    def set_width(self, width: int):
        super().set_width(width)
        super().set_height(width)

    @override
    def set_height(self, height: int):
        super().set_width(height)
        super().set_height(height)

    def set_side(self, side: int):
        super().set_width(side)
        super().set_height(side)

    @override
    def __str__(self) -> str:
        return f"Square(side={self.width})"


my_rect = Rectangle(24, 10)
my_sqr = Square(5)
print(my_rect.get_picture())
print(my_sqr.get_diagonal())
