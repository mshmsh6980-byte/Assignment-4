class BankAccount:
    def __init__(self, owner,account_no, balance=0):
        self.owner = owner
        self.balance = balance
        self.account_no = account_no
    def deposit(self, amount):
        self.balance += amount
        return f" deposited {amount}$,new balance is {self.balance}$ "
    def withdraw(self, amount):
        if amount > self.balance:
            return "insufficient funds!"
        self.balance -= amount
        return f" withdrawn {amount}$ Remaining balance {self.balance}$ "
    def balances(self):
        return f"{self.balance}$"

account=BankAccount("Ahmed",5,555)
print(account.deposit(8888))
print(account.withdraw(8888))
print(account.balances())
