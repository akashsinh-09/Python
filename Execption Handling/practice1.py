try:
    num1= int(input("Enter the first number:"))
    num2 = int(input("Enter the second number:"))

    result = num1/num2
    print("Result:",result)
    
except ValueError:
    print("The invalid input!")

except ZeroDivisionError:
    print("You cannot divide by zero!")

finally:
    print("Program executed completely!")