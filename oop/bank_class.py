class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    # debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs. ", amount, " was debited")
        print('Total Balance: ', self.get_balance())

    # credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs. ", amount, " was credited")
        print('Total Balance: ', self.get_balance())

    # current balance
    def get_balance(self):
        return self.balance

acc = Account(10000, 15401)
acc.debit(500)
acc.credit(1000)
