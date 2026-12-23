class CreditCard:
    def payment(self):
        print("Payment done using Credit Card!")

class UPI:
    def payment(self):
        print("Payment done using UPI!")
        
class Cash:
    def payment(self):
        print("Payment done using the Cash!")
        
cc=CreditCard()
upi=UPI()
cash=Cash()

payments = [cc,upi,cash]

for payment in payments:
    payment.payment()