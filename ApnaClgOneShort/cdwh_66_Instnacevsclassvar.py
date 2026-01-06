print("Instance vs Class Variables")
print("Instance var related to perticular object of the class")
print("class Variables are common to the all objects of the class")
class Employee:
    parentCompany="Alpha" #class Variable
    def __init__(self,name):
        self.name=name  #instance variables
        self.company="Wipro"#instance variables
    def show(self):
        print("Name: ",self.name,"\n company:",self.company,"\n PArent Company:",self.parentCompany)
emp1=Employee("Fatema")
emp1.show()
# Employee.show(emp1)
#changing the instance variable   
emp1.company="TCS"
emp1.parentCompany="India"
print("Employee: ",Employee.parentCompany)  #dont change the class vaiable only change it for the emp1
print("Fatema Parent Compay: ",emp1.parentCompany)

emp1.show()
emp2=Employee("rohan")
emp2.show()
#changing the class Var
Employee.parentCompany="Google"
print("Emp1: ",emp1.parentCompany)  #india 
print("Emp2: ",emp2.parentCompany)
print("Employee: ",Employee.parentCompany)
