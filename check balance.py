class bankaccount :
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance
    def savings_account(self):
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)
class checking_account(bankaccount):
    def __init__(self, account_number, balance, overdraft_limit):
        super().__init__(account_number, balance)
        self.overdraft_limit = overdraft_limit
    def display_checking_account(self):
        self.savings_account()
        print("Overdraft Limit:", self.overdraft_limit)
x=checking_account("987467879", 100000, 50000)
x.display_checking_account()
 