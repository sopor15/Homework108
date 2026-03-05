class BankAccount:

    def __init__(self, name, balance, secret):
        self.name = name
        self._balance = balance
        self._secret = secret

    def withdraw(self):
        print("==== Withdrawing Balance ====")
        secret = input("Input your secret number: ")

        if secret == self._secret:
            amount = float(input("Input your amount: "))
            remain = self._balance - amount

            if remain < 0:
                print("Your balance is not enough.")
            else:
                self._balance = remain
                print("Withdrawal successfully")
                print(f"Your remaining balance is: {self._balance}")
        else:
            print("We don't know you.")

    def check_balance(self):
        print("==== Checking Balance ====")
        secret = input("Input your secret number: ")

        if secret == self._secret:
            print(f"Hello User: {self.name}")
            print(f"Your remaining balance is {self._balance}")
        else:
            print("Sorry we don't know you.")

    def deposit(self):
        amount = float(input("Input deposit amount: "))
        self._balance += amount
        print(f"Your new balance is {self._balance}")


class SavingAccount(BankAccount):

    def calculate_interest(self):
        print("Calculating interest")
        self._balance += 10
        print(f"Your balance now is {self._balance}")


class StudentBankAccount(BankAccount):

    def withdraw(self):
        print("==== Student Withdraw ====")
        secret = input("Input your secret number: ")

        if secret == self._secret:
            amount = float(input("Input your amount: "))

            if amount > 500:
                print("Student cannot withdraw more than $500")
            else:
                remain = self._balance - amount
                if remain < 0:
                    print("Your balance is not enough")
                else:
                    self._balance = remain
                    print("Withdrawal successfully")
                    print(f"Your remaining balance is {self._balance}")
        else:
            print("We don't know you.")


class PremiumSaving(SavingAccount):

    def deposit(self):
        amount = float(input("Input deposit amount: "))
        bonus = amount * 0.02
        self._balance += amount + bonus

        print(f"You received 2% bonus: {bonus}")
        print(f"Your new balance is {self._balance}")


class BusinessAccount(BankAccount):

    def take_loan(self):
        loan = float(input("Input loan amount: "))
        self._balance += loan
        print(f"Loan approved: {loan}")
        print(f"Your new balance is {self._balance}")


# Create accounts
sopor = StudentBankAccount("Sopor", 1000, "111")
ch_por = PremiumSaving("Chhum Sopor", 5000, "222")
opio = BusinessAccount("Opio Cafe", 10000, "333")


while True:
    print("\n===== Choose Bank Account =====")
    print("1. Student Account")
    print("2. Premium Saving")
    print("3. Business Account")
    print("4. Exit")

    choice = input("Select account: ")

    if choice == "1":
        sopor.withdraw()
        sopor.deposit()
        sopor.check_balance()

    elif choice == "2":
        ch_por.withdraw()
        ch_por.deposit()
        ch_por.calculate_interest()
        ch_por.check_balance()

    elif choice == "3":
        opio.withdraw()
        opio.deposit()
        opio.take_loan()
        opio.check_balance()

    elif choice == "4":
        print("Thank you for using the bank system.")
        break

    else:
        print("Invalid choice, try again.")