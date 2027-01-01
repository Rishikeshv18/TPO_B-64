#use of Super Keyword.
class Company:
    def get_company_nam(self):
        print("In parent class company")
        return "AMAZON COMPANY LIMITED"

class Employee(Company):
    def info(self):
        #calling the parent class method using super keyword
        c_name=super().get_company_nam()
        print("Rishikesh Vairat works in",c_name)
      
#Creating object of Employee class
emp = Employee()
emp.info()
#emp.get_employee_name()