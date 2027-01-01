# Bank Options Program

'''balance = 10000

def deposit(balance):
    try:
        deposit = int(input("Enter deposit amount: "))

        if deposit > 0:
            balance = balance + deposit
            print("Updated Balance =", balance)
        else:
            print("Please enter a positive amount")

    except ValueError:
        print("Invalid Input! Please enter numbers only.")

    return balance


def withdraw(balance):
    try:
        withdraw = int(input("Enter withdraw amount: "))

        if withdraw <= 0:
            print("Please enter a positive amount")

        elif withdraw <= balance:
            balance = balance - withdraw
            print("Withdraw =", withdraw)
            print("Updated Balance =", balance)

        else:
            print("Insufficient Balance")

    except ValueError:
        print("Invalid Input! Please enter numbers only.")

    return balance


def show_balance(balance):
    print("Your Current Balance =", balance)


while True:
    print("\n-------BANK MENU-------")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")

    try:
        c = int(input("Select your choice: "))

        if c == 1:
            balance = deposit(balance)

        elif c == 2:
            balance = withdraw(balance)

        elif c == 3:
            show_balance(balance)

        elif c == 4:
            print("Thank you for using our bank!")
            break

        else:
            print("Invalid Choice! Select between 1 and 4.")

    except ValueError:
        print("Invalid Input! Please enter numbers only.")'''