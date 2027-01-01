#create a student dictionary to store a student's details
'''student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

# i) Display complete dictionary
print(student)

# ii) Display student's age
print("Student Age:", student["Age"])'''

# Create a dictionary named products with the following data:
'''products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}

# i) Display Mouse price
print("Mouse Price:", products["Mouse"])

# ii) Update Keyboard price
products["Keyboard"] = 1200

print(products)
'''

#3.Write a function calculate_grade() that accepts marks and returns:
'''print("=====CALCULATE GRADE=====")
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

marks = int(input("Enter marks: "))
print("Grade:", calculate_grade(marks))'''

#4. Write a function reverse_number() that accepts an integer and returns the reversed number.
'''def reverse_number(num):
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return reverse

num = int(input("Enter a number: "))
print("Reversed Number:", reverse_number(num))'''


