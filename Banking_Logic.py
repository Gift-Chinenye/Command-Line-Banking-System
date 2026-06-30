import re
import getpass

class Account:
    def __init__(self, account_number, name, password):
        self.account_number = account_number
        self.name = name
        self.password = password  
        self.balance = 0.0
        self.history = []
        self.log_transaction("Account created", 0.0)

    def log_transaction(self, action_type, amount):
        self.history.append({"type": action_type, "amount": amount, "balance": self.balance})

    def deposit(self, amount):
        if amount <= 0:
            print("❌ Deposit amount must be positive.")
            return False
        self.balance += amount
        self.log_transaction("Deposit", amount)
        print(f"✅ Successfully deposited ${amount:.2f}. New Balance: ${self.balance:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Withdrawal amount must be positive.")
            return False
        if amount > self.balance:
            print("❌ Insufficient funds.")
            return False
        self.balance -= amount
        self.log_transaction("Withdrawal", amount)
        print(f"✅ Successfully withdrew ${amount:.2f}. New Balance: ${self.balance:.2f}")
        return True


class Bank:
    def __init__(self):
        self.accounts = {}  
        self.next_account_number = 1001

    def validate_password(self, password):
        if len(password) < 8:
            return False, "Password must be at least 8 characters long."
        if not re.search(r"[A-Z]", password):
            return False, "Password must contain at least one uppercase letter."
        if not re.search(r"[a-z]", password):
            return False, "Password must contain at least one lowercase letter."
        if not re.search(r"\d", password):
            return False, "Password must contain at least one digit."
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>_]", password):
            return False, "Password must contain at least one special character."
        return True, "Strong password."

    def print_password_conditions(self, attempts_left):
        print("\n🔒 --- Password Requirements ---")
        print("1. At least 8 characters long")
        print("2. At least one uppercase letter (A-Z)")
        print("3. At least one lowercase letter (a-z)")
        print("4. At least one numerical digit (0-9)")
        print("5. At least one special character (e.g., !, @, #, $, %)")
        print(f"⚠️  {attempts_left} attempt(s) remaining.")
        print("---------------------------------")

    def create_account(self, name):
        attempts = 3
        while attempts > 0:
            password = getpass.getpass("\nCreate a secure password: ")
            confirm_password = getpass.getpass("Confirm your password: ")

            if password != confirm_password:
                attempts -= 1
                print("\n❌ Passwords do not match.")
                if attempts > 0:
                    self.print_password_conditions(attempts)
                continue

            is_strong, message = self.validate_password(password)
            
            if is_strong:
                acc_num = str(self.next_account_number)
                new_account = Account(acc_num, name, password)
                self.accounts[acc_num] = new_account
                self.next_account_number += 1
                print(f"🎉 Account successfully created! Your Account Number is: {acc_num}")
                return acc_num
            else:
                attempts -= 1
                print(f"\n❌ Weak Password: {message}")
                if attempts > 0:
                    self.print_password_conditions(attempts)
        
        print("\n❌ Too many failed password attempts. Account creation aborted.")
        return None

    def authenticate(self, account_number, password):
        if account_number in self.accounts and self.accounts[account_number].password == password:
            return self.accounts[account_number]
        print("❌ Invalid account number or password.")
        return None

    def transfer(self, sender_acc, target_acc_num, amount):
        if amount <= 0:
            print("❌ Transfer amount must be positive.")
            return
        if target_acc_num not in self.accounts:
            print("❌ Destination account not found.")
            return
        if sender_acc.account_number == target_acc_num:
            print("❌ You cannot transfer money to yourself.")
            return
        
        if sender_acc.balance >= amount:
            receiver_acc = self.accounts[target_acc_num]
            sender_acc.balance -= amount
            receiver_acc.balance += amount
            
            sender_acc.log_transaction(f"Transfer to Acc {target_acc_num}", amount)
            receiver_acc.log_transaction(f"Transfer from Acc {sender_acc.account_number}", amount)
            print(f"✅ Successfully transferred ${amount:.2f} to Account {target_acc_num}.")
        else:
            print("❌ Insufficient funds for transfer.")