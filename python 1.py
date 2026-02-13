class Blankaccount:
    interest_rate = 0.2
    def__init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        def deposit (self, amount)
            self.balance += amount
            def withdraw(self, amount):
                if amount <= self.balance:
                    self.balance -=amount
                else:
                    print("insufficient funds")
                    def get_balance(self):
                        return self.balance
                    account =Blankaccount ("Marwa", 1000)
                    account.deposit(500)
                    print(account.get_balance())
                    