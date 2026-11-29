class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def calculate_area(self):
        print("Площа:",self.width * self.height )
    def calculate_perimetr(self):
        print("Периметр:", 2 * (self.width + self.height))
width = int(input("Введіть ширину:"))   
height = int(input("Введіть висоту:"))     

rectangle = Rectangle(width, height)

rectangle.calculate_area()
rectangle.calculate_perimetr()