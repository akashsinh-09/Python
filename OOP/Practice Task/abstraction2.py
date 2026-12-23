from abc import ABC,abstractmethod

class Payment(ABC):
    
    @abstractmethod
    def pay(self):
        pass

class UPI(Payment): 
    
    def pay(self):
        print("Payment done using UPI!")
        
class CreditCard(Payment):
    
    def pay(self):
        print("Payment done using CreditCard!")
        

upi=UPI()
upi.pay()

cc=CreditCard()
cc.pay()