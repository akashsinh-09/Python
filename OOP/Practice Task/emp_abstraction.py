from abc import ABC,abstractmethod

class Employee(ABC):
    
    @abstractmethod
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee) :
    
    def calculate_salary(self,salary):
        print("Full time employee salary:",salary)
        
class PartTimeEmployee(Employee):

    def calculate_salary(self,rate,hours):
        
        salary=rate*hours
        print("Part time employee salary:",salary)
        

femp=FullTimeEmployee()
femp.calculate_salary(30000)

pemp=PartTimeEmployee()
pemp.calculate_salary(200,80)
