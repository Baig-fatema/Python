print("OOPS")
class Employee:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal
    def Info(self):
        print("Name: ",self.name," Salary: ",self.sal)

emp=Employee("fatema",34000)
emp.Info()