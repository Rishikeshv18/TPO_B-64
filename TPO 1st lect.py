#Hello world 
'''print("Hello World")'''

#Greater number selection
'''a=int(input("Enter your 1st number:"))
b=int(input("Enter your 2nd number:"))
if (a>b):
    print("a is greater")
else:
    print("b is greater")'''

#voting age checker 
'''Age=int(input("Enter your Age:"))
Criteria_age=18
if (Age>=Criteria_age):
    print("You are eligible for voting")
else:
    print("You are not eligible, The least age is 18 in India")'''

#balance checking of user
'''min_bal=2000
balance=8000
with_amt=int(input("Enter amount:"))
if(with_amt<=min_bal):
    print("Invalid amount, cant be withdrawn")
elif(balance-with_amt < min_bal):
    print("Insufficient balance")
else:
    print("amount is withdrawable")
    balance=balance-with_amt
    print("avail balance",balance)'''

#BREAKKKKKKKKKK(12:00PM, 26/11/2026)

#selection of mathematical Operations
'''a = int(input("Enter your 1st number:"))
b = int(input("Enter your 2nd number:"))

c = input("Select your choice:\n1.Addition\n2.Subtraction\n3.Division\n4.Multiplication\n")

if c == "1":
    print("Addition =", a + b)
elif c == "2":
    print("Subtraction =", a - b)
elif c == "3":
    if b != 0:
        print("Division =", a / b)
    else:
        print("Cannot divide by zero!")
elif c == "4":
    print("Multiplication =", a * b)
else:
    print("Invalid choice!")'''


# Bank options program

'''balance=100001
c = input("\nSelect your choice again:\n1. Deposit\n2. Withdraw\n3. Show Balance\n")

if c == "1":
    deposit = int(input("Enter deposit amount: "))
    balance = balance + deposit
    print("Updated Balance =", balance)

elif c == "2":
    withdraw = int(input("Enter withdrawal amount: "))
    if withdraw <= balance:
        balance = balance - withdraw
        print("Updated Balance =", balance)
    else:
        print("Insufficient Balance")

elif c == "3":
    print("Current Balance =", balance)

else:
    print("Invalid Choice")'''

