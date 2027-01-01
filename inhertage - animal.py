class Animal:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

    def get_no_of_legs(self):
        return "4 legs"


animal = Animal("Dog")

print("ANIMAL NAME:",animal.get_name())
print("NUMBER OF LEGS:", animal.get_no_of_legs())