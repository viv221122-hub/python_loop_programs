print("BANK MANAGEMENT SYSTEM STARTED")
accounts = {}


def create_account():
    account_number = input("Enter account number: ")

    if account_number in accounts:
        print("Account already exists!")
        return

    name = input("Enter account holder name: ")

    try:
        balance = float(input("Enter initial deposit: "))

        if balance < 0:
            print("Initial deposit cannot be negative.")
            return

        accounts[account_number] = {
            "name": name,
            "balance": balance
        }

        print("Account created successfully!")

    except ValueError:
        print("Please enter a valid amount.")


def deposit_money():
    account_number = input("Enter account number: ")

    if account_number not in accounts:
        print("Account not found!")
        return

    try:
        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        accounts[account_number]["balance"] += amount
        print("Money deposited successfully!")

    except ValueError:
        print("Please enter a valid amount.")


def withdraw_money():
    account_number = input("Enter account number: ")

    if account_number not in accounts:
        print("Account not found!")
        return

    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")

        elif amount > accounts[account_number]["balance"]:
            print("Insufficient balance!")

        else:
            accounts[account_number]["balance"] -= amount
            print("Money withdrawn successfully!")

    except ValueError:
        print("Please enter a valid amount.")


def check_balance():
    account_number = input("Enter account number: ")

    if account_number in accounts:
        balance = accounts[account_number]["balance"]
        print("Available Balance:", balance)
    else:
        print("Account not found!")


def account_details():
    account_number = input("Enter account number: ")

    if account_number in accounts:
        account = accounts[account_number]

        print("\n----- ACCOUNT DETAILS -----")
        print("Account Number:", account_number)
        print("Account Holder:", account["name"])
        print("Account Balance:", account["balance"])
    else:
        print("Account not found!")


def main():
    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Account Details")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            account_details()
        elif choice == "6":
            print("Thank you for using our banking system!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()