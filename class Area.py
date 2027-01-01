'''import math


class circle:

    def area(self, r):
        return math.pi * r * r


r = int(input("Enter radius: "))
obj = circle()
print("Area:", round(obj.area(r),3))'''

class Course_info:
    collegeName = "Sarswati College of Engineering"

    def __init__(self, course_name, number):
        self.course_name = course_name
        self.number = number

    def showInfo(self):
        print(
    "My course is",
    self.course_name,
    "of duration",
    self.number,
    "at",
    self.collegeName,
)
        
c1 = Course_info("Btech CSE AIML", "3 years")
c1.showInfo()