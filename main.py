from abc import ABC, abstractmethod
from datetime import datetime


class Account(ABC):
    """Abstract base class demonstrating Abstraction & Encapsulation."""

    def __init__(self, account_number: str, holder_name: str, balance: float = 0.0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = balance  # Encapsulated private attribute
        self.__transactions: list[str] = []
        if balance > 0:
            self._record(f"Initial deposit: +₹{balance:.2f}")

    def get_balance(self) -> float:
        return self.__balance

    def _update_balance(self, amount: float) -> None:
        self.__balance += amount

    def _record(self, detail: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__transactions.append(f"[{timestamp}] {detail}")

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self._update_balance(amount)
        self._record(f"Deposited: +₹{amount:.2f} | Balance: ₹{self.__balance:.2f}")
        print(f"Deposited ₹{amount:.2f}. New Balance: ₹{self.__balance:.2f}")

    @abstractmethod
    def withdraw(self, amount: float) -> None:
        """Subclasses implement specific withdrawal rules (Polymorphism)."""
        pass

    def show_history(self) -> None:
        print(f"\n--- Transaction History ({self.account_number} - {self.holder_name}) ---")
        if not self.__transactions:
            print("No transactions yet.")
            return
        for entry in self.__transactions:
            print(entry)


class SavingsAccount(Account):
    """Inherits from Account; enforces minimum balance rule."""

    MIN_BALANCE = 500.0

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if self.get_balance() - amount < self.MIN_BALANCE:
            print(f"Denied: Minimum balance of ₹{self.MIN_BALANCE:.2f} must be maintained.")
            return
        self._update_balance(-amount)
        self._record(f"Withdrew: -₹{amount:.2f} | Balance: ₹{self.get_balance():.2f}")
        print(f"Withdrew ₹{amount:.2f}. New Balance: ₹{self.get_balance():.2f}")


class CurrentAccount(Account):
    """Inherits from Account; allows overdraft up to a limit."""

    def __init__(self, account_number: str, holder_name: str, balance: float = 0.0, overdraft_limit: float = 2000.0):
        super().__init__(account_number, holder_name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if self.get_balance() + self.overdraft_limit < amount:
            print("Denied: Overdraft limit exceeded.")
            return
        self._update_balance(-amount)
        self._record(f"Withdrew: -₹{amount:.2f} | Balance: ₹{self.get_balance():.2f}")
        print(f"Withdrew ₹{amount:.2f}. New Balance: ₹{self.get_balance():.2f}")


def main() -> None:
    accounts: dict[str, Account] = {}

    while True:
        print("\n1. Create Account\n2. Deposit\n3. Withdraw\n4. Check Balance\n5. Transaction History\n6. Exit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                print("Account already exists.")
                continue
            name = input("Holder Name: ").strip()
            acc_type = input("Type (1 = Savings, 2 = Current): ").strip()
            initial = float(input("Initial Deposit: ").strip() or 0)
            if acc_type == "1":
                accounts[acc_no] = SavingsAccount(acc_no, name, initial)
            elif acc_type == "2":
                accounts[acc_no] = CurrentAccount(acc_no, name, initial)
            else:
                print("Invalid account type.")
                continue
            print("Account created successfully.")

        elif choice in {"2", "3", "4", "5"}:
            acc_no = input("Enter Account Number: ").strip()
            acc = accounts.get(acc_no)
            if not acc:
                print("Account not found.")
                continue
            if choice == "2":
                acc.deposit(float(input("Amount to deposit: ").strip()))
            elif choice == "3":
                acc.withdraw(float(input("Amount to withdraw: ").strip()))
            elif choice == "4":
                print(f"Current Balance: ₹{acc.get_balance():.2f}")
            elif choice == "5":
                acc.show_history()

        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()