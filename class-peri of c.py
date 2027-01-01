import math

class Circle:

    def __init__(self, radius, pi=3.14):
        self.radius = radius
        self.pi = pi

    def Peri_circle(self):
        return 2 *3.14 *self.radius

    def Area_circle(self):
        return 3.14 * self.radius * self.radius

r = int(input("Enter radius of circle: "))
circle = Circle(r)
print("PERIMETER OF CIRCLE:", circle.Peri_circle()) 