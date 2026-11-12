"""
TASK: 01 Bankaccount Class

# Skills - https://www.w3schools.com/python/python_oop.asp Highly recommend you visit this site.
Create class with the following attributes:
- Owner
- Balance
- Log
With the following methods:
- deposit()
- withdraw() with validation or an overdraft validation
- get_balance()
- get_log() of all transactions

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""
import datetime

class Bankaccount:
    def __init__(self,o,b):
        self.owner = o
        self.balance = float(b)
        self.log = []

    def deposit(self):
        time = datetime.datetime.now().strftime("%Y/%m/%d %H:%M")
        amount = float(input("How much money to add\n"))
        self.balance += amount
        self.log.append("deposited:" + str(amount) + " " + time) 

    def withdraw(self):
        time = datetime.datetime.now().strftime("%Y/%m/%d %H:%M")
        amount = float(input("How much money to withdrawn\n"))
        if amount <= self.balance:
            self.balance -= amount
            self.log.append("withdrew:" + str(amount) + " " + time)
        else:
            print("you do not have enough money. you only have:", self.balance)

    def getbalance(self):
        print(self.balance)

    def getlog(self):
        print(self.log)

def datainput():
    name = input("Enter your name\n")
    balance = float(input("what is the balance\n"))
    account = Bankaccount(name,balance)
    return account

    
def menu(account, decision):
    while decision.upper() != "NONE":
        if decision.upper() == "DEPOSIT":
            account.deposit()
        elif decision.upper() == "WITHDRAW":
            account.withdraw()
        elif decision.upper() == "GET BALANCE":
            account.getbalance()
        elif decision.upper() == "GET LOG":
            account.getlog()
        else:
            print("Invalid entry, retry")
        decision = input("enter 'Deposit' to add to balance, enter 'withdraw' to withdraw from balance, enter 'get balance' to see balance, enter 'get log' to get the log of transactions\n")



if __name__ == "__main__":
    menu(datainput(), input("enter 'Deposit' to add to balance, enter 'withdraw' to withdraw from balance, enter 'get balance' to see balance, enter 'get log' to get the log of transactions\n"))    