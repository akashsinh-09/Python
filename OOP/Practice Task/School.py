class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def person_info(self):
        print("=====Person Details=====")
        print("Name :",self.name)
        print("Age  :",self.age)
        
class Teacher(Person):
    def __init__(self, name, age,subject):
        super().__init__(name, age)
        self.subject=subject
        
    def teacher_info(self):
        self.person_info()
        print("Subject :",self.subject)
        
class Principal(Teacher):
    def __init__(self, name, age, subject,school_name):
        super().__init__(name, age, subject)
        self.school_name=school_name
        
    def principal_info(self):
        self.teacher_info()
        print("School Name:",self.school_name)
        
s1=Principal("Amit",40,"Mathematics","ABC school")

s1.principal_info()