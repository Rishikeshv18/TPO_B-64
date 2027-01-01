'''class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance is {self.balance}.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance is {self.balance}.")

    def get_balance(self):
        return self.balance'''

'''class Bank:
    def __init__(self, ac_no, bal):
        self.ac_no = ac_no
        self.bal = bal

    def deposit(self, amount):
        self.bal=self.bal+amount
        print(f"Deposited {amount}. New balance is {self.bal}.")

    def get_balance(self):
        print("Balance is:", self.bal)


#i/p - ac no, balance
ac_no=10000
bal=2000
amount =3000

b1= Bank(ac_no, bal)
b1.deposit(amount)
b1.get_balance() '''