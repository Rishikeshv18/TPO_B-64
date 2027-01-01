class Circle:
    def Area_circle(radius, pi=3.14):
        return pi*radius*radius
   
def Peri_circle(radius, pi=3.14):
        return 2 * pi * radius
    
r=int(input("Enter radius of circle: "))
print("AREA OF CIRCLE:", Area_circle(r))
print("PERIMETER OF CIRCLE:", Peri_circle(r))

Area_circle = Circle.Area_circle
Peri_circle = Circle.Peri_circle
    