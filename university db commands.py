import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "MyNewPassword@123",
    database = "University_db"
    )
    if connection.is_connected():
        print("Connected to MySQL database")
        # insert_query = "INSERT INTO Departments (dept_id, dept_name, hod) VALUES (11,'Chemical Engineering ','Dr.Vairat')"
        # cursor = connection.cursor()
        # cursor.execute(insert_query)
        # connection.commit()
        # print("Data inserted successfully into Departments table")

    #update query
        # query="UPDATE Departments SET hod = 'Dr. Ramesh' WHERE dept_id = 9"
        # cursor = connection.cursor()
        # cursor.execute(query)
        # connection.commit()

    # delete query 
        # parent_query ="DELETE FROM Departments WHERE dept_name = 'Chemical Engineering '"
        # cursor = connection.cursor()
        # cursor.execute(parent_query)
        # connection.commit()

    #Fetchall
    cursor.execute("SELECT * FROM Departments")
    Myresult-cursor.fetchall()
    for data in Myresult:
        print(data)
except Error as e:
    print(f"Error occured - {e}")

finally:
    if connection.is_connected():
        connection.close()
        print("MySQL connection is closed")