import getpass
# Importing the Bank class from Banking_Logic module
from Banking_Logic import Bank

def main():
    bank = Bank()
    print("=== Welcome to Afrika Bank ===")

    while True:
        print("\n--- Main Menu ---")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter your name: ")
            bank.create_account(name)

        elif choice == "2":
            acc_num = input("Enter Account Number: ")
            password = getpass.getpass("Enter Password: ")
            account = bank.authenticate(acc_num, password)

            if account:
                print(f"\nWelcome back, {account.name}!")
                while True:
                    print("\n--- Account Menu ---")
                    print("1. View Balance")
                    print("2. Deposit")
                    print("3. Withdraw")
                    print("4. Transfer Funds")
                    print("5. Generate Transaction Summary")
                    print("6. Logout")
                    acc_choice = input("Select an option: ")

                    if acc_choice == "1":
                        print(f"💰 Current Balance: ${account.balance:.2f}")
                    elif acc_choice == "2":
                        try:
                            amt = float(input("Enter deposit amount: "))
                            account.deposit(amt)
                        except ValueError:
                            print("❌ Invalid input. Please enter a number.")
                    elif acc_choice == "3":
                        try:
                            amt = float(input("Enter withdrawal amount: "))
                            account.withdraw(amt)
                        except ValueError:
                            print("❌ Invalid input. Please enter a number.")
                    elif acc_choice == "4":
                        target = input("Enter destination account number: ")
                        try:
                            amt = float(input("Enter transfer amount: "))
                            bank.transfer(account, target, amt)
                        except ValueError:
                            print("❌ Invalid input. Please enter a number.")
                    elif acc_choice == "5":
                        print(f"\n--- Transaction History for Acc {account.account_number} ---")
                        for tx in account.history:
                            print(f"- {tx['type']}: ${tx['amount']:.2f} | Balance: ${tx['balance']:.2f}")
                    elif acc_choice == "6":
                        print("Logged out successfully.")
                        break
                    else:
                        print("❌ Invalid option.")
        elif choice == "3":
            print("Thank you for using our banking system. Goodbye!")
            break
        else:
            print("❌ Invalid option.")

if __name__ == "__main__":
    main()