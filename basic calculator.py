
#Basic calculator using defination function

num1 = int(input("ENTER 1st NUMBER = "))
num2 = int(input("ENTER 2nd NUMBER = "))  
print("=========CALC==========")
def addition(num1, num2):
    s = num1 + num2
    print("SUM =", s)
    return s                                 
def subtraction(num1, num2):
    s = num1 - num2
    print("SUBS =", s)
    return s

def multiplication(num1, num2):
    m = num1 * num2
    print("MULTI =", m)
    return m

def division(num1, num2):
    if num2 == 0:                            
        print("Cannot divide by zero")
        return None
    d = num1 / num2
    print("DIV =", d)
    return d

addition(num1, num2)        
subtraction(num1, num2)
multiplication(num1, num2)
division(num1, num2)