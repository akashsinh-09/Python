class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.__marks=marks
        
    def get_marks(self):
        return self.__marks
    
    def set_marks(self,marks):
            
        if marks >= 0 and marks <= 100:
            self.__marks=marks
            print("Marks Added Successfully!")
            
        else:
            print("Invalid Marks!")
    
    def student_info(self):
        print("====Student Details====")
        print("Name :",self.name)
        print("Roll NO.",self.roll_no)
        print("Marks :",self.get_marks())
        
        
s1=Student("Akash",81,95)
s1.student_info()
print()
s2=Student("Priyanshu",80,95)
s2.student_info()
print()
s3=Student("Mohit",79,90)   
s3.student_info() 
     