
class InsufficientBalanceError(Exception):
    pass

try:
    balance=int(input( "Enter the Balance:"))
    withdrwal=int(input("Enter withdrawl amount:"))
    if withdrwal > balance:
        raise InsufficientBalanceError("Invalid Balance!")

except InsufficientBalanceError as e:
    print(e)

except ValueError:
    print("Please enter valid numbers!")
            
else:
        balance-=withdrwal
        print("Remaining Balance:",balance)