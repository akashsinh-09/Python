class Employee:
    def __init__(self,name,employee_id):
        self.name=name
        self.emp_id=employee_id
        
    def employee_info(self):
        print("=====Employee Details=====")
        print("Name       :",self.name)
        print("Employee ID:",self.emp_id)
        
class Manager(Employee):
    def __init__(self, name, employee_id,department):
        super().__init__(name, employee_id)
        self.department=department
        
    def manager_info(self):
        self.employee_info()
        print("Department :",self.department)
        

emp1=Manager("Akash",8181,"Data Analyst")

emp1.manager_info()