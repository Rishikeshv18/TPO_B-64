try:
    num = int(input("Enter any number : "))
    result = 100 / num
    print("result = ", result)

except ZeroDivisionError:
    print("Dont enter 0, it will give an error")

except ValueError:
    print("Please enter numeric value.")