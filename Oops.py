class Person:
    Dept= "CSE AIML"

    def __init__(self, name, age):
        self.name = name
        self.age = age
    def getAge(self):
        return self.age
   


    
p1= Person("RISHI", 20)
p1_name = p1.name
print("Name =",p1_name)

p1_age = p1.getAge() #get age but using method
print("Age =",p1_age)

p_dept= Person.Dept #get dept but using method
print("Department =",p_dept)
