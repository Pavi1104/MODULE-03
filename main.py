
from abc import ABC, abstractmethod

# Parent class
class Account(ABC):

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
        self.history = []

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append(f"Deposited: {amount}")
            print("Deposit successful")

    def get_balance(self):
        return self.__balance

    @abstractmethod
    def withdraw(self, amount):
        pass


# Child class 1
class SavingsAccount(Account):

    def withdraw(self, amount):
        if amount > 0 and self.get_balance() - amount >= 500:
            self._Account__balance = self.get_balance() - amount
            self.history.append(f"Withdrawn: {amount}")
            print("Withdrawal successful")
        else:
            print("Minimum balance of 500 required")


# Child class 2
class CurrentAccount(Account):

    def withdraw(self, amount):
        if amount > 0 and amount <= self.get_balance() + 2000:
            self._Account__balance = self.get_balance() - amount
            self.history.append(f"Withdrawn: {amount}")
            print("Withdrawal successful")
        else:
            print("Overdraft limit exceeded")


# Create object
account = SavingsAccount("Pavithra", 5000)

print("Account Holder:", account.name)

account.deposit(1000)
account.withdraw(2000)

print("Final Balance:", account.get_balance())
print("Transaction History:", account.history)
