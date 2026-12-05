class BankAccount:
    # for private balance and private history
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance
        self.__history = []


    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.__history.append(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.__history.append(f"Withdrew: {amount}")
        else:
            print("Withdrawal amount must be positive and less than or equal to the balance.")

    def get_balance(self):
        return self.__balance

    def get_history(self):
        return self.__history

    def show_history(self):
        print("Transaction History:")
        for transaction in self.__history:
            print(transaction)


bank_account = BankAccount(1000)
bank_account.deposit(500)
bank_account.withdraw(200)
print("Current Balance:", bank_account.get_balance())
bank_account.show_history()



