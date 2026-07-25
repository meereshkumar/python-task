class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def show_balance(self):
        print(self.name, self.balance)

a = BankAccount("Meeresh", 5000)
a.show_balance()