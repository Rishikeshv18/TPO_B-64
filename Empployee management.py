class employee:
    def __init__(self, emp_name, emp_no, emp_dept, salary):
        self.name = emp_name
        self.roll_no = emp_no
        self.marks = emp_dept
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Emp ID:", self.roll_no)
        print("Department:", self.marks)
        print("Salary:", self.salary)
        print("-" * 30)

class EmployeeManagementSystem:
    def __init__(self):
        self.employeeList = []

    def add_employee(self, emp_name, emp_id, emp_dept, salary):
        employee = employee(emp_name, emp_id, emp_dept, salary)
        self.employeeList.append(employee)
        return True 

    def display_employee(self):
        if not self.employeeList:
            print("NO EMPLOYEE RECORD FOUND.")
            return
        for employee in self.employeeList:
            employee.display()

    def find_employee_by_id(self, emp_id):
        for employee in self.employeeList:
            if employee.emp_id == emp_id:
                employee.display()
                return
            print("EMPLOYEE WITH ID",emp_id,"NOT FOUND ! LOL.")

def main():

    ems = EmployeeManagementSystem()
    while True:
        print("\n----EMPLOYEE MANAGEMENT SYSTEM----")
        print("1.ADD EMPLOYEE")
        print("2.DISPLAY ALL EMPLOYEES")
        print("3.FIND EMPLOYEE BY ID")
        print("4.EXITSSSS")

        choice=input("ENTER YOUR CHOICE:")

        if choice == "1":
            emp_name = input("ENTER EMPLOYEE NAME:")
            emp_id = input("ENTER EMPLOYEE ID:")
            emp_dept = input("ENTER EMPLOYEE DEPARTMENT:")
            salary = int(input("ENTER EMPLOYEE SALARY:"))
            ems.add_employee(emp_name, emp_id, emp_dept, salary)
            print("EMPLOYEE ADDED SUCCESSFULLY!")

        elif choice == "2" :
            print("\n----DISPLAYING ALL EMPLOYEES----")
            ems.display_employee()

        elif choice == "3":
            emp_id = input("ENTER EMPLOYEE ID TO SEARCH:")
            ems.find_employee_by_id(emp_id)

        elif choice == "4":
            print("EXITING...")
            break

        else:
            print("INVALID CHOICE! PLEASE TRY AGAIN.")

if __name__ == "__main__":
    main()