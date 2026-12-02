class Employee:
    def __init__(self,name,employee_id):
        self.name=name
        self.emp_id=employee_id
        
    def employee_info(self):
        print("====Employee Info====")
        print("Name       :",self.name)
        print("Employee ID:",self.emp_id)

class Developer(Employee):
    def __init__(self, name, employee_id,programming_language):
        super().__init__(name, employee_id)
        self.programming_language=programming_language
        
    def developer_info(self):
        self.employee_info()
        print("Programming Language:",self.programming_language)
        
class Designer(Employee):
    def __init__(self, name, employee_id,design_tool):
        super().__init__(name, employee_id)
        self.design_tool=design_tool
        
    def designer_info(self):
        self.employee_info()
        print("Design Tool:",self.design_tool)

dev1=Developer("Akash",1001,"Python")
d1=Designer("Mohit",1002,"Photosop")

dev1.developer_info()
print()
d1.designer_info()