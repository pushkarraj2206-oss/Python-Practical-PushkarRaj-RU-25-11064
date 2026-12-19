# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 3 | Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0
    minimum_balance = 0.0

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number
        self.holder = holder
        self.__balance = float(opening_balance)
        self.history = [f"Account opened with Rs. {opening_balance:,.2f}"]
        BankAccount.total_accounts += 1

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            return False, "Deposit amount must be positive."
        self.__balance += amount
        self.history.append(f"Deposited Rs. {amount:,.2f} | Balance: Rs. {self.__balance:,.2f}")
        return True, f"Deposited Rs. {amount:,.2f}. New balance: Rs. {self.__balance:,.2f}"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Withdrawal amount must be positive."
        if self.__balance - amount < BankAccount.minimum_balance:
            return False, f"Overdraft protection: insufficient funds. Available: Rs. {self.__balance:,.2f}"
        self.__balance -= amount
        self.history.append(f"Withdrew Rs. {amount:,.2f} | Balance: Rs. {self.__balance:,.2f}")
        return True, f"Withdrew Rs. {amount:,.2f}. New balance: Rs. {self.__balance:,.2f}"

    def transfer(self, other, amount):
        if other is self:
            return False, "Cannot transfer to the same account."
        success, message = self.withdraw(amount)
        if not success:
            return False, message
        other.deposit(amount)
        self.history.append(f"Transferred Rs. {amount:,.2f} to {other.account_number}")
        other.history.append(f"Received Rs. {amount:,.2f} from {self.account_number}")
        return True, f"Transferred Rs. {amount:,.2f} to {other.account_number}."

    def yearly_interest(self):
        return self.__balance * BankAccount.interest_rate / 100

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return len(number) == 10 and number.isdigit()

    def __str__(self):
        return (f"Account {self._account_number} | Holder: {self.holder} | "
                f"Balance: Rs. {self.__balance:,.2f}")


accounts = {}


def read_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid amount. Please enter a number.")


def get_account(prompt):
    number = input(prompt).strip()
    account = accounts.get(number)
    if account is None:
        print("Account not found.")
    return account


def create_account():
    number = input("Enter 10-digit account number: ").strip()
    if not BankAccount.validate_account_number(number):
        print("Invalid account number. It must be exactly 10 digits.")
        return
    if number in accounts:
        print("Account number already exists.")
        return
    holder = input("Enter account holder name: ").strip()
    opening = read_float("Enter opening balance: ")
    if opening < 0:
        print("Opening balance cannot be negative.")
        return
    accounts[number] = BankAccount(number, holder, opening)
    print(f"Account created. Total accounts: {BankAccount.total_accounts}")


while True:
    print("\n===== Banking Application =====")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. View account details & history")
    print("6. List all accounts")
    print("7. Update bank interest rate")
    print("8. Show yearly interest for an account")
    print("9. Exit")
    choice = input("Enter your choice (1-9): ").strip()

    if choice == "1":
        create_account()
    elif choice == "2":
        account = get_account("Enter account number: ")
        if account:
            print(account.deposit(read_float("Enter amount: "))[1])
    elif choice == "3":
        account = get_account("Enter account number: ")
        if account:
            print(account.withdraw(read_float("Enter amount: "))[1])
    elif choice == "4":
        source = get_account("Enter source account number: ")
        target = get_account("Enter destination account number: ") if source else None
        if source and target:
            print(source.transfer(target, read_float("Enter amount: "))[1])
    elif choice == "5":
        account = get_account("Enter account number: ")
        if account:
            print(account)
            for entry in account.history:
                print(f"  - {entry}")
    elif choice == "6":
        if not accounts:
            print("No accounts available.")
        for account in accounts.values():
            print(account)
        print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
    elif choice == "7":
        BankAccount.update_interest_rate(read_float("Enter new interest rate (%): "))
        print(f"Interest rate updated to {BankAccount.interest_rate}%")
    elif choice == "8":
        account = get_account("Enter account number: ")
        if account:
            print(f"Yearly interest at {BankAccount.interest_rate}%: Rs. {account.yearly_interest():,.2f}")
    elif choice == "9":
        print("Exiting. Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1 to 9.")
