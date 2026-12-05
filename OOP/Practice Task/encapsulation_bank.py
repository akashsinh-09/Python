class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.__balance=balance
        
    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        
        if amount <=0 :
            print("Please Enter a valid amount!")
        else:
            self.__balance += amount
            print("Balance Added Successfully!")
        
    def withdraw(self,amount):
        
        if amount > self.__balance:
            print("Insufficient Balance!")
            
        elif amount <= 0:
            print("Invalid Amount!")
            
        else:
            self.__balance -= amount
            print("Amount Withdraw Successfully!")
            
            
m1=BankAccount("Akashsinh",10000)
# print("Available Balance:", m1.get_balance())
# m1.deposit(2000)
print("Available Balance:", m1.get_balance())
m1.withdraw(-1000)
print("Available Balance:", m1.get_balance())