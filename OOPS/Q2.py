class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def is_square(self):
        return self.length == self.width

    def show(self):
        print(f"Length: {self.length}, Width: {self.width}, Area: {self.area()}, Perimeter: {self.perimeter()}, Is Square: {self.is_square()}")





rectangle1 = Rectangle(10, 4)
rectangle2 = Rectangle(5, 5)
        
rectangle1.show()
rectangle2.show()   