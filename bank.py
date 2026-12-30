class BankAccount:
    """Represent a bank account."""

    def __init__(self, name, account_number):
        self.name = name
        self.account_number = account_number
        self.balance = 0.0

    def deposit(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise ValueError("Amount must be a valid number.")

        if amount <= 0 or not float(amount) < float("inf"):
            raise ValueError("Amount must be positive and finite.")

        self.balance = round(self.balance + amount, 2)

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise ValueError("Amount must be a valid number.")

        if amount <= 0 or not float(amount) < float("inf"):
            raise ValueError("Amount must be positive and finite.")

        if amount > self.balance:
            raise ValueError("Insufficient balance.")

        self.balance = round(self.balance - amount, 2)

    def display(self):
        print("-" * 35)
        print(f"Account holder: {self.name}")
        print(f"Account number: {self.account_number}")
        print(f"Balance: {self.balance:.2f}")
        print("-" * 35)
