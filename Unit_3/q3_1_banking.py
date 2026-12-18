# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 3
# Question Number: 3.1

from decimal import Decimal, InvalidOperation


def amount_in_rupees(value):
    try:
        amount = Decimal(str(value))
        if not amount.is_finite() or not 0 < amount <= 10**12:
            raise ValueError("Enter a positive amount up to 10^12.")
        if amount != amount.quantize(Decimal("0.01")):
            raise ValueError("Use at most two decimal places.")
        return amount
    except InvalidOperation:
        raise ValueError("Enter a valid amount.") from None


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, number, owner):
        if not self.validate_account_number(number) or not owner.strip():
            raise ValueError("Supply a six-digit account number and an owner.")
        self._account_number = number
        self.owner = owner.strip()
        self.__balance = Decimal("0.00")
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return len(number) == 6 and number.isascii() and number.isdigit()

    @classmethod
    def update_interest_rate(cls, rate):
        rate = float(rate)
        if not 0 <= rate <= 100:
            raise ValueError("Rate must be between 0 and 100.")
        cls.interest_rate = rate

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        amount = amount_in_rupees(amount)
        self.__balance += amount
        self.history.append(f"Deposit +{amount:.2f}")

    def withdraw(self, amount):
        amount = amount_in_rupees(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        self.history.append(f"Withdrawal -{amount:.2f}")

    def transfer(self, other, amount):
        if not isinstance(other, BankAccount) or other is self:
            raise ValueError("Choose another account.")
        amount = amount_in_rupees(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        other.__balance += amount
        self.history.append(f"To {other._account_number} -{amount:.2f}")
        other.history.append(f"From {self._account_number} +{amount:.2f}")


def main():
    accounts = {}
    while True:
        print(f"\nAccounts: {BankAccount.total_accounts} | Interest: {BankAccount.interest_rate:g}%")
        print("1. Open  2. Deposit  3. Withdraw  4. Transfer  5. Statement  6. Set rate  0. Exit")
        choice = input("Option: ").strip()
        try:
            if choice == "0":
                break
            if choice == "6":
                BankAccount.update_interest_rate(input("New rate (%): "))
                continue
            if choice not in ("1", "2", "3", "4", "5"):
                raise ValueError("Invalid option.")
            number = input("Account number (6 digits): ").strip()
            if choice == "1":
                if number in accounts:
                    raise ValueError("Account already exists.")
                accounts[number] = BankAccount(number, input("Owner: "))
                print("Account opened.")
                continue
            account = accounts[number]
            if choice == "2":
                account.deposit(input("Deposit amount: "))
            elif choice == "3":
                account.withdraw(input("Withdrawal amount: "))
            elif choice == "4":
                recipient = accounts[input("Recipient number: ").strip()]
                account.transfer(recipient, input("Transfer amount: "))
            else:
                print("Statement for", account.owner)
                print("\n".join(account.history) or "No transactions.")
            print(f"Balance: Rs. {account.balance:.2f}")
        except KeyError:
            print("Account not found.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
