import mysql.connector
from mysql.connector import Error

try: 
    connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "MyNewPassword@123",
    database = "EmployeeDB"
    )

    '''if connection.is_connected():
        print("Connected to MySQL database")
        cursor = connection.cursor()
        insert_query = "INSERT INTO Employees (FirstName, LastName, Email, Salary, Gender, DepartmentID ) VALUES ('Riya','Patel','riya@gmail.com',65000,'F',1)"
        cursor.execute(insert_query)
        connection.commit()'''

    # if connection.is_connected():
    #     cursor= connection.cursor()
    #     insert_query2="INSERT INTO departments(DepartmentName,Location) VALUES(%s,%s)"
    #     values=("Media","Mumbai")
    #     cursor.execute(insert_query2,values)
    #     connection.commit()

    ## adding multiple rows ##
    if connection.is_connected():
            cursor= connection.cursor()
        #     insert_query = "INSERT INTO departments(departmentname, location) VALUES(%s, %s)"
        #     VALUES = [
        #   ("social media", "Mumbai"),
        #   ("PR", "Pune"),
        #   ("NGO", "Bangalore"),
        #   ("Data Science", "Bangalore")
        #   ]
        #     cursor.executemany(insert_query, VALUES)
        #     connection.commit()

    ## Update row ##
            # query = "UPDATE employees SET LastName = 'Sharma' where FirstName = 'Pooja'"
            # cursor.execute(query)
            # connection.commit()
            # print("DONE!")

    ## Delete row ##
    #error foreign key constraint 
    # parent_query = "DELETE FROM employee_project WHERE EmployeeID = 1"
    # cursor.execute(parent_query)
    # connection.commit()
    # query = "DELETE FROM employees WHERE FirstName = 'Rahul'"
    # cursor.execute(query)
    # connection.commit()
    # print("DONE BRO !")

    ## Fetch All ##
#     cursor.execute("SELECT * FROM departments")
#     myresult = cursor.fetchall()
#     for data in myresult:
#          print(data)
    # query = "SELECT * FROM departments where location = 'Delhi'"
    # cursor.execute(query)
    # myresult = cursor.fetchall()
    # for data in myresult:
    #     print(data)

    # query = "SELECT * FROM employees order by FirstName"
    # cursor.execute(query)
    # myresult = cursor.fetchall()
    # for data in myresult:
    #     print(data)

    query = "SELECT E.EmployeeID, E.FirstName, E.LastName,P.ProjectName FROM Employees E JOIN Employee_Project EP ON E.EmployeeID= EP.EmployeeID JOIN Projects P ON EP.ProjectID=P.ProjectID"
    cursor.execute(query)
    myresult = cursor.fetchall()
    for data in myresult:
            print(data)

    

except Error as e:
    print(f"Error occured - {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("ITS DONE BRO !")

       



