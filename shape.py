class Shape:
    def area(self):
        print("Area of shape")


# Derived class: Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        area = math.pi * self.radius * self.radius
        print("Area of Circle:", area)


# Derived class: Rectangle
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        area = self.length * self.width
        print("Area of Rectangle:", area)


# Create objects
circle = Circle(7)
rectangle = Rectangle(10, 5)

# Display areas
circle.area()
rectangle.area()