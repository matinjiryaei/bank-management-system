from random import randint

from bank import BankAccount


class Bank:
    """Manage bank accounts."""

    def __init__(self):
        self.accounts = {}

    def _generate_account_number(self):
        while True:
            account_number = randint(10000, 99999)

            if account_number not in self.accounts:
                return account_number

    def create_account(self, name):
        name = name.strip()

        if not name:
            raise ValueError("Account holder name cannot be empty.")

        if not any(char.isalpha() for char in name):
            raise ValueError("Account holder name must contain letters.")

        account_number = self._generate_account_number()
        account = BankAccount(name, account_number)

        self.accounts[account_number] = account

        return account

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def get_all_accounts(self):
        return list(self.accounts.values())

    def deposit(self, account_number, amount):
        account = self.get_account(account_number)

        if account is None:
            raise ValueError("Account not found.")

        account.deposit(amount)

    def withdraw(self, account_number, amount):
        account = self.get_account(account_number)

        if account is None:
            raise ValueError("Account not found.")

        account.withdraw(amount)

    def delete_account(self, account_number):
        account = self.get_account(account_number)

        if account is None:
            return False

        if account.balance != 0:
            raise ValueError(
                "Cannot delete an account with a non-zero balance."
            )

        del self.accounts[account_number]

        return True

    def transfer(self, from_account_number, to_account_number, amount):
        source = self.get_account(from_account_number)
        destination = self.get_account(to_account_number)

        if source is None:
            raise ValueError("Source account not found.")

        if destination is None:
            raise ValueError("Destination account not found.")

        if from_account_number == to_account_number:
            raise ValueError("Cannot transfer to the same account.")

        source.withdraw(amount)
        destination.deposit(amount)
