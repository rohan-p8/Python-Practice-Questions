from abc import ABC, abstractmethod

class Payment(ABC):             # abstract class

    @abstractmethod
    def pay(self, amount):      # abstract method
        pass

class UpiPayment(Payment):
 
    def pay(self, amount):
        print(f"Paid {amount} using UPI")

class CardPayment(Payment):

    def pay(self, amount):
        print(f"Paid {amount} using card")

payment = UpiPayment()

payment.pay(500)