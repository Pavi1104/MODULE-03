# Python Banking System (Module 03 - OOP)

An Object-Oriented Python CLI banking application demonstrating **Abstraction**, **Encapsulation**, **Inheritance**, and **Polymorphism**.

## Class Diagram

```text
+-----------------------------------+
|        <<abstract>>               |
|           Account                 |
+-----------------------------------+
| + account_number: str             |
| + holder_name: str                |
| - __balance: float                |
| - __transactions: list[str]       |
+-----------------------------------+
| + get_balance(): float            |
| + deposit(amount: float): None    |
| + withdraw(amount: float)*: None  |
| + show_history(): None            |
+-----------------------------------+
           ^               ^
           |               |
+--------------------+   +----------------------------+
|   SavingsAccount   |   |       CurrentAccount       |
+--------------------+   +----------------------------+
| + MIN_BALANCE=500  |   | + overdraft_limit: float   |
+--------------------+   +----------------------------+
| + withdraw(amount) |   | + withdraw(amount)         |
+--------------------+   +----------------------------+