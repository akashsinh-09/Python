class Employee:
    def work(self):
        print("Employee is doing general work")
        
class Developer(Employee):
    def work(self):
        super().work()
        print("Developer is writing Python code")
        
dev=Developer()
dev.work()