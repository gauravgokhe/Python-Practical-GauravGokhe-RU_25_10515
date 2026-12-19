# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 3
# Question Number: 3.1
# Multi-Account Banking Application
# Design a BankAccount class with private balance (__balance),
# protected account number, transaction history list, and
# class variables tracking total accounts and bank interest rate.
# Implement deposit(), withdraw() (with overdraft protection),
# transfer() between two account objects, @classmethod to
# update interest rate, and @staticmethod to validate account
# numbers. Build an interactive CLI menu to manage multiple accounts.

import math

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, number):
        self._account_number = number
        self.__balance = 0
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if not math.isfinite(amount) or amount <= 0:
            print("Invalid amount.")
            return False
        self.__balance += amount
        self.history.append(f"Deposit: {amount:.2f}")
        return True

    def withdraw(self, amount):
        if not math.isfinite(amount) or amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance.")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrawal: {amount:.2f}")
        return True

    def transfer(self, other, amount):
        if other is self:
            print("Choose a different account.")
            return False
        if self.withdraw(amount):
            other.deposit(amount)
            self.history.append(f"Transfer to {other._account_number}: {amount:.2f}")
            other.history.append(f"Transfer from {self._account_number}: {amount:.2f}")
            return True
        return False

    def display(self):
        print(f"Account: {self._account_number} | Balance: {self.__balance:.2f}")
        print("History:", self.history)

    @classmethod
    def update_interest_rate(cls, rate):
        if not math.isfinite(rate) or rate < 0:
            raise ValueError("Invalid interest rate.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        # Assume a valid account number has six digits.
        return len(number) == 6 and number.isdigit()

accounts = {}
while True:
    print("\n1. Create  2. Deposit  3. Withdraw  4. Transfer  5. Display  6. Interest rate  7. List accounts  0. Exit")
    choice = input("Choice: ")
    try:
        if choice == "0":
            break
        elif choice == "1":
            number = input("Enter six-digit account number: ")
            if BankAccount.validate_account_number(number) and number not in accounts:
                accounts[number] = BankAccount(number)
                print("Account created.")
            else:
                print("Invalid or duplicate account number.")
        elif choice in ("2", "3", "4", "5"):
            account = accounts[input("Account number: ")]
            if choice == "2":
                account.deposit(float(input("Amount: ")))
            elif choice == "3":
                account.withdraw(float(input("Amount: ")))
            elif choice == "4":
                other = accounts[input("Receiver account number: ")]
                account.transfer(other, float(input("Amount: ")))
            else:
                account.display()
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New interest rate (%): ")))
            print("Interest rate updated.")
        elif choice == "7":
            for account in accounts.values():
                account.display()
            print("Total accounts:", BankAccount.total_accounts)
            print("Interest rate:", BankAccount.interest_rate, "%")
        else:
            print("Invalid choice.")
    except KeyError:
        print("Account not found.")
    except ValueError as e:
        print("Error:", e)
