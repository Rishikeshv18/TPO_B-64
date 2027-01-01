import math

class shape:
    def area():
        pass
    def perimeter():
        pass
class Circle(shape):#child class

    def __init__(self,r):
        self.r=r

    def area(self):
        return math.pi * r * r


    def perimeter(self):
        return 2 * math.pi * r

r=int(input("ENTER RADIUS:"))
c1=Circle(r)
c_area = round(c1.area(),3)
c_perimeter = round(c1.perimeter(),)
print("Area of circle is:",c_area)
print("Perimeter of circle is:",c_perimeter)