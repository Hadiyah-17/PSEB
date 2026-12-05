import math
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
        print(f"Area of rectangle is: {areaRect}")
    def perimeter(self):
        return( 2 * (self.length + self.width))
        print(f"Perimeter of rectangle is: {perimeter}")
    def is_square(self):
        
            if self.length == self.width:
                print("This is a sqaure")
            else:
                print("This is a rectnagle")

r1 = Rectangle(10,4)
r2 = Rectangle(5, 5)

print(r1.area())
print(r1.perimeter())
print(r1.is_square())
print(r2.area())
print(r2.perimeter())
print(r2.is_square())