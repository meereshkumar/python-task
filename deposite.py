class bankaccount:
    def __init__(self):
        self.__balance = 0

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit amount:", amount)
        else:
            print("Amount must be positive")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Withdraw amount:", amount)
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Current balance:", self.__balance)


x = bankaccount()
x.deposit(5000)
x.withdraw(2000)
x.display_balance()
