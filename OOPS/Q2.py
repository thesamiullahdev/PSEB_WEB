#Rectangle calculator
#  Make a class Rectangle with length and perimeter() and width . 
# Add three methods: area() , is_square() (True when both sides are equal).
#  Test it with a 10 × 4 and a 5 × 5 rectangle.
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def is_square(self):
        return self.length == self.width

# Test with a 10 × 4 rectangle
rect1 = Rectangle(10, 4)
print(f"Area of rectangle 1: {rect1.area()}")
print(f"Is rectangle 1 a square? {rect1.is_square()}")

# Test with a 5 × 5 rectangle
rect2 = Rectangle(5, 5)
print(f"Area of rectangle 2: {rect2.area()}")
print(f"Is rectangle 2 a square? {rect2.is_square()}")



