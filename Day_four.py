class BankAccount:

    def __init__(self,account_num,name,balance=0):
        self.account_num = account_num
        self.name = name  
        self.balance = balance

    def deposit(self,amount):
        self.amount = amount
        if amount > 0 :
            self.balance+= amount
        return f"{self.amount} amount are deposited and your new balance is {self.balance}"
    
    def withdraw(self,amount):
        self.amount = amount
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return f"{self.amount} amount are with draw from your account and your new balacnce is {self.balance}"
        else:
            print("Insufficent balance ")
            
    def check_balance(self):
        return f"your account balance {self.balance}"



a1 = BankAccount(1234,"jawad ali",3000)
print(a1.deposit(3000))
print(a1.withdraw(1000))
print(a1.check_balance())



