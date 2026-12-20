from random import randrange


class BankAccount:
    """Represent a basic bank account."""

    account_numbers: set[int] = set()

    def __init__(self, name: str) -> None:
        self.name = name
        self.balance: float = 0.0
        self.account_number = self._generate_account_number()

    @classmethod
    def _generate_account_number(cls) -> int:
        """Generate a unique five-digit account number."""
        while True:
            account_number = randrange(10000, 100000)

            if account_number not in cls.account_numbers:
                cls.account_numbers.add(account_number)
                return account_number

    def display(self) -> None:
        """Display account information."""
        print("-" * 30)
        print(f"Account holder: {self.name}")
        print(f"Account number: {self.account_number}")
        print(f"Balance: {self.balance:.2f}")

    def deposit(self, amount: float) -> None:
        """Deposit money into the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance += amount
        self.display()

    def withdraw(self, amount: float) -> None:
        """Withdraw money from the account."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise ValueError("Insufficient balance.")

        self.balance -= amount
        self.display()