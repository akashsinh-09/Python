class InsufficientBalanceError(Exception):
    pass
try:
    Balance=int(input("Enter the balance:"))
    Amount=int(input("Enter the withdrawal amount:"))
    
    if Amount <= 0:
        raise ValueError("Withdrawal amount must be greater than zero!")

    if Amount > Balance:
            raise InsufficientBalanceError("Invalid Balance!")
    
except InsufficientBalanceError as e:
    print(e)

except ValueError as e:
    print(e)

else:
    Balance -= Amount
    print("Remaining Balance:",Balance)

finally:
    print("ATM transcation completed!")