class Demo:
    name="fatem"
    id=123
    is_valid=True
    


print(Demo.id)    
d=Demo()
print(d.name)
print(d.is_valid)

class Employee:
    language="py" #class Attribute
    salary=120000
    def Emp_name(self,name):
        self.emp_name=name #instance attribute
    
    def get_Info(self):
        print(self.emp_name)
        print(self.salary,self.language)


emp=Employee()
emp.Emp_name("Fatema")
print(emp.salary,emp.language)   

print(emp.emp_name)
emp.language="Java"  #instane Attrbute
print(emp.language)

Employee.language="PHP" #class Attribute
print(emp.language)


#instance attribute has higher prefrence

Employee.get_Info(emp)
emp.get_Info()


# static method

class Student:
    college="SBES"
    std="BCSTY"
    def student_name(self,name):
        self.name=name
    
    def Print_Info(self):
        print(self.name,self.std,self.college)

    #static method
    @staticmethod
    def Greet(msg):
        print(f"Hello! {msg}")

s=Student()
s.student_name("Fatema")
s.Print_Info()
s.Greet("Students")
print(s.name)

#constructor
class Bank:
    branch="khuldabad"
    # def __init__(self):   python not support constructor overloading
    #     print("More details not define")
    def __init__(self,name,user,worth):  #dunder method it is automatically call
        self.name=name
        self.user=user
        self.worth=worth


b=Bank("SBI",205,34000)
print(b.branch,b.name,b.user,b.worth)

b2=Bank()

