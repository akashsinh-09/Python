class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.__balance=balance
        
    def deposit(self,amount):
            
        if amount <=0:
            print("Enter the valid amount")
        else:
            self.__balance +=amount
            print("Money Deposite Successfully!")
            
    def withdraw(self,amount):
        if self.__balance < amount:
            print("No sufficient Balance ")
        
        elif amount <=0:
            print("Please enter a valid amount!")
            
        else:   
            self.__balance -=amount
            print("Money Withdraw Successfully!")
        
    def get_balance(self):
        return self.__balance
    
    
account = BankAccount("Aakash", 5000)

account.deposit(2000)
account.withdraw(1000)

print("Available Balance:", account.get_balance())