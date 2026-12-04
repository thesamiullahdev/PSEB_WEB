# Bank account with history 
# Make a BankAccount with a private balance and a private history list.
#  refuse 0 or less, deposit() must withdraw() must refuse more than the balance, and both must save a line in the history.
#  Add get_balance() and show_history() .

class BankAccount:
    def __init__(self):
        self.__balance = 0
        self.__history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
            return
        self.__balance += amount
        self.__history.append(f"Deposited: Rs. {amount}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance for withdrawal.")
            return
        self.__balance -= amount
        self.__history.append(f"Withdrew: Rs. {amount}")

    def get_balance(self):
        return self.__balance

    def show_history(self):
        print("Transaction History:")
        for entry in self.__history:
            print(entry)


# Example usage
account = BankAccount()
account.deposit(1000)
account.withdraw(500)
print(f"Current Balance: Rs. {account.get_balance()}")
account.show_history()


account.withdraw (600) 
print(f"Current Balance: Rs. {account.get_balance()}")

account.deposit(-200)
print(f"Current Balance: Rs. {account.get_balance()}")