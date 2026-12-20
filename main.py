from bank import BankAccount


def main() -> None:
    account = BankAccount("Matin Jiryaei")

    while True:
        print("\n" + "=" * 30)
        print(f"Welcome, {account.name}!")
        print("=" * 30)

        print("1. Show account number")
        print("2. Show account balance")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Quit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                print(f"Account number: {account.account_number}")

            elif choice == "2":
                account.display()

            elif choice == "3":
                amount = float(input("Deposit amount: "))
                account.deposit(amount)

            elif choice == "4":
                amount = float(input("Withdrawal amount: "))
                account.withdraw(amount)

            elif choice == "5":
                print("Thank you for using this project!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()