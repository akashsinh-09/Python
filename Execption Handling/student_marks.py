try:
    marks=int(input("Enter the student total marks:"))
    subjects=int(input("Enter the total subjects:"))

    average=marks/subjects

except ValueError:
    print("This is invalid value!")
    
except ZeroDivisionError:
    print("Can't divided by zero!")
    
else:
    if average > 100:
        print("Invalid Numbers")
    else:
        print("Average is:",average)
    
finally:
    print("Calculation completed!")