# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, name, balance=0):
        self._account_number = acc_no
        self.name = name
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1
        self.history.append(f"Account created with balance {balance}")

    @staticmethod
    def validate_account(acc_no):
        return str(acc_no).isdigit() and len(str(acc_no)) == 10

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append(f"Deposited: {amount}")
            print("Deposit successful!")
        else:
            print("Invalid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount <= self.__balance:
            self.__balance -= amount
            self.history.append(f"Withdrawn: {amount}")
            print("Withdrawal successful!")
        else:
            print("Insufficient balance!")

    def transfer(self, receiver, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            receiver.__balance += amount

            self.history.append(f"Transferred: {amount}")
            receiver.history.append(f"Received: {amount}")

            print("Transfer successful!")
        else:
            print("Transfer failed!")

    def show_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Balance:", self.__balance)

    def show_history(self):
        print("\nTransaction History:")
        for transaction in self.history:
            print(transaction)

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate
        print("Interest rate updated:", rate, "%")


accounts = {}

while True:
    print("\n--- BANK MANAGEMENT SYSTEM ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        acc_no = input("Enter 10-digit account number: ")

        if BankAccount.validate_account(acc_no):
            if acc_no not in accounts:
                name = input("Enter account holder name: ")
                balance = float(input("Enter opening balance: "))

                if balance >= 0:
                    accounts[acc_no] = BankAccount(
                        acc_no, name, balance
                    )
                    print("Account created successfully!")
                else:
                    print("Invalid opening balance.")
            else:
                print("Account already exists.")
        else:
            print("Invalid account number.")

    elif choice in ["2", "3", "5", "6"]:
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            account = accounts[acc_no]

            if choice == "2":
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)

            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)

            elif choice == "5":
                account.show_balance()

            elif choice == "6":
                account.show_history()
        else:
            print("Account not found.")

    elif choice == "4":
        sender = input("Enter sender account number: ")
        receiver = input("Enter receiver account number: ")

        if sender in accounts and receiver in accounts:
            amount = float(input("Enter transfer amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account not found.")

    elif choice == "7":
        rate = float(input("Enter new interest rate: "))
        if rate >= 0:
            BankAccount.update_interest_rate(rate)
        else:
            print("Invalid interest rate.")

    elif choice == "8":
        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == "9":
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid choice. Try again.")
