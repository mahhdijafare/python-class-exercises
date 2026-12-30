class Rectangle:
    def __init__(self, rectangle_width, rectangle_height):
        self.rectangle_width = rectangle_width
        self.rectangle_height = rectangle_height

    def calculate_area(self):
        return self.rectangle_width * self.rectangle_height

    def calculate_perimeter(self):
        return 2 * (self.rectangle_width + self.rectangle_height)


my_rectangle = Rectangle(9, 5)

print("Area:", my_rectangle.calculate_area())
print("Perimeter:", my_rectangle.calculate_perimeter())
