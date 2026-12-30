from bank_manager import Bank


def display_menu():
    print("\n" + "=" * 40)
    print("       BANK MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Create Account")
    print("2. Find Account")
    print("3. Display All Accounts")
    print("4. Deposit")
    print("5. Withdraw")
    print("6. Transfer")
    print("7. Check Balance")
    print("8. Delete Account")
    print("0. Exit")
    print("=" * 40)


def read_account_number(message="Enter account number: "):
    value = input(message).strip()

    try:
        account_number = int(value)
    except ValueError:
        raise ValueError("Account number must be a valid integer.")

    if not 10000 <= account_number <= 99999:
        raise ValueError("Account number must contain five digits.")

    return account_number


def read_amount():
    value = input("Enter amount: ").strip()

    try:
        amount = float(value)
    except ValueError:
        raise ValueError("Amount must be a valid number.")

    if amount <= 0 or amount == float("inf") or amount == float("-inf"):
        raise ValueError("Amount must be positive and finite.")

    return amount


def create_account(bank):
    name = input("Enter account holder name: ")

    account = bank.create_account(name)

    print("\nAccount created successfully!")
    account.display()


def find_account(bank):
    account_number = read_account_number()
    account = bank.get_account(account_number)

    if account is None:
        print("Account not found.")
        return

    account.display()


def display_accounts(bank):
    accounts = bank.get_all_accounts()

    if not accounts:
        print("No accounts available.")
        return

    for account in accounts:
        account.display()


def deposit_money(bank):
    account_number = read_account_number()
    amount = read_amount()

    bank.deposit(account_number, amount)

    account = bank.get_account(account_number)

    print("Deposit completed successfully.")
    print(f"New balance: {account.balance:.2f}")


def withdraw_money(bank):
    account_number = read_account_number()
    amount = read_amount()

    bank.withdraw(account_number, amount)

    account = bank.get_account(account_number)

    print("Withdrawal completed successfully.")
    print(f"New balance: {account.balance:.2f}")


def transfer_money(bank):
    source = read_account_number("Enter source account number: ")
    destination = read_account_number("Enter destination account number: ")
    amount = read_amount()

    bank.transfer(source, destination, amount)

    print("Transfer completed successfully.")


def check_balance(bank):
    account_number = read_account_number()
    account = bank.get_account(account_number)

    if account is None:
        print("Account not found.")
        return

    print(f"Current balance: {account.balance:.2f}")


def delete_account(bank):
    account_number = read_account_number()

    confirmation = input(
        "Are you sure you want to delete this account? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    if bank.delete_account(account_number):
        print("Account deleted successfully.")
    else:
        print("Account not found.")


def main():
    bank = Bank()

    print("Welcome to Bank Management System!")

    while True:
        display_menu()

        choice = input("Select an option: ").strip()

        try:
            if choice == "1":
                create_account(bank)

            elif choice == "2":
                find_account(bank)

            elif choice == "3":
                display_accounts(bank)

            elif choice == "4":
                deposit_money(bank)

            elif choice == "5":
                withdraw_money(bank)

            elif choice == "6":
                transfer_money(bank)

            elif choice == "7":
                check_balance(bank)

            elif choice == "8":
                delete_account(bank)

            elif choice == "0":
                print("Thank you for using our banking system.")
                break

            else:
                print("Invalid menu option. Please try again.")

        except ValueError as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
