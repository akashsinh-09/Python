class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def person_info(self):
        print("====Surgeon Details=====")
        print("Name :",self.name)
        print("Age  :",self.age)
        
class Doctor(Person):
    def __init__(self, name, age,specialization,experience):
        super().__init__(name, age)
        self.special=specialization
        self.exp=experience
        
    def doctor_info(self):
        self.person_info()
        print("Specialization :",self.special)
        print("Experience     :",self.exp)
        
class Surgeon(Doctor):
    def __init__(self, name, age, specialization, experience,operation_type,operation_fee):
        super().__init__(name, age, specialization, experience)
        self.op_type=operation_type
        self.op_fee=operation_fee
        
    def surgeon_info(self):
        self.doctor_info()
        print("Operation Type:",self.op_type)
        print("Operation Fee :",self.op_fee)
        
d1=Surgeon("Dr. Patel",35,"Cardiology","10 Years","Heart Surgery",50000)

d1.surgeon_info()