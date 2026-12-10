class Account:
    def __inti__(self,bal,acc)
        self.balance = bal
        self.Account = acc

    def debit (self,amount):
        self.balance -= amount
        print("Rs", amount "was debited your account")
        print("total balance =")

    def credit (self,amount)
        self.balance += amount 
        print("Rs",amount,"was credited your account")
        print("total balance ")  

    def   




    # def __init__(self, account_id, account_name, balance):
    #     self.account_id = account_id
    #     self.account_name = account_name
    #     self.balance = balance

    # def deposit(self, amount):
    #     if amount > 0:
    #         self.balance += amount
    #         return True
    #     return False

    # def withdraw(self, amount):
    #     if 0 < amount <= self.balance:
    #         self.balance -= amount
    #         return True
    #     return False

    # def get_balance(self):
    #     return self.balance

    # def __str__(self):
    #     return f"Account ID: {self.account_id}, Name: {self.account_name}, Balance: {self.balance}"