class Vehicle:
    def info(self):
        print("This is a vehicle")

class Car(Vehicle):
    def Car_info(self, name):
        print("Car name is :", name)

class Truck(Vehicle):
    def truck_info(self, name):
        print("Truck name is :",name) 

obj1= Car()
obj1.info
obj1.Car_info("BMW")

obj2= Truck()
obj2.info
obj2.truck_info("TATA")