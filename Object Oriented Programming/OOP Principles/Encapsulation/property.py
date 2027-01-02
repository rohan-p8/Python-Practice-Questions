
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance  # private variable

    @property                   # getter method
    def balance(self):
        return self.__balance  

    @balance.setter             # setter method
    def balance(self, amount):
        if amount < 0:
            print("Invalid balance. Please enter a non-negative value.")
        else:
            self.__balance = amount  

account = BankAccount(1000)

print("Initial balance:", account.balance)  # Output: 1000

account.balance = 1500  # Update balance to 1500
print("Updated balance:", account.balance)  # Output: 1500