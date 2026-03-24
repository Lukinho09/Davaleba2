import random
from functools import wraps

def log_transaction(func):
    def wrapper(self,amount):
        print("Tranzakcia Daiwko")
        print("Mflobeli ",self.mflobeli)
        print("ID ",self.accid)
        print("Type: ",func.__name__)
        print("Amount ",amount)
        
        func(self,amount)
        
        print("Axali Balansi", self._balance)
        print("Tranzakciis Dasasruli ")
    return wrapper

class bankacc:
    def __init__(self,mflobeli,accid,balance):
        self.mflobeli=mflobeli
        self.accid=accid
        self._balance=balance
    
    @log_transaction
    def deposit(self,amount):
        if amount<=0:
            print("Arasakmarisi Tanxa")
            return
        if amount>100:
            amount+=amount*0.05
        self._balance+=amount
        
    @log_transaction
    def withdraw(self,amount):
        if amount<=0:
            print("Araswori ricxvi")
            
        self._balance-=amount
        
        if self._balance<0:
            print("Jarima 10$")
            self._balance-=10
            
    def show_balance(self):
        print("Mflobeli ",self.mflobeli)
        print("ID ",self.accid)
        print("Balansi ",self._balance)
    
    
def account_generator():
    names=["Luka","Nika","Giorgi","Ana","Mari"]

    for i in range(3):
        mflobeli=random.choice(names)
        accid=random.randint(1000,9999)
        balance=random.randint(50,200)

        yield bankacc(mflobeli,accid,balance)
    
accounts=account_generator()

acc1=next(accounts)
acc2=next(accounts)
acc3=next(accounts)

acc1.show_balance()
acc1.deposit(150)
acc1.withdraw(300)

acc2.show_balance()
acc2.deposit(50)
acc2.withdraw(20)

acc3.show_balance()
    
            
            
        