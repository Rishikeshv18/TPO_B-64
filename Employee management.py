class Employee:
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
        self.employeesList = []

    def add_employee(self,emp_name, emp_no, emp_dept, salary):
        employee = Employee(emp_name, emp_no, emp_dept, salary)
        self.employeesList.append(employee)
        return True

    def display_students(self):
        if not self.studentsList:
            print("NO STUDENTS RECORD FOUND.")
            return

        for student in self.studentsList:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()
                return
        print("STUDENT WITH ROLL NUMBER", roll_no, "NOT FOUND!.")


def main():
    
    sms = StudentManagementSystem()

    while True:
        print("\n--- STUDENT MANAGEMENT SYSTEM ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student by Roll Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = int(input("Enter marks: "))
            sms.add_student(name, roll_no, marks)
            print("STUDENT ADDED SUCCESSFULLY!")

        elif choice == "2":
            print("\n--- STUDENT RECORDS ---")
            sms.display_students()

        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            sms.find_student(roll_no)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()