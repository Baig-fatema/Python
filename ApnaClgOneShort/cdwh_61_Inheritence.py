print("Inheritence: ")
class Employee:
    def __init__(self,name,role):
        self.name=name
        self.role=role
    def Info(self):
        print(f"Name: {self.name} \n Role: {self.role}")

class Coder(Employee):
    def __init__(self, name, role,position,id):
        super().__init__(name, role)
        self.position=position
        self.id=id
    def Info(self):  #overriding the method
        super().Info() #calling the super class 
        print(f"Position: {self.position}  \n Id: {self.id}")  
    @staticmethod
    def  code_info():
        print("Coding language: python")

emp=Employee("fatema","SDE")
emp.Info()
cd=Coder("Amena","Programmer","HR",123)
cd.Info()
cd.code_info()
