import datetime
print("Class methods,regular methods")
class Employee:
    num_of_emps=0
    raise_amt=1.04
    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay
        Employee.num_of_emps+=1
    #alternative constructor
    @classmethod
    def split_String(cls,empstr): 
        first,last,pay=empstr.split("-")
        return cls(first,last,pay)
    def fullname(self):
        print(f"{self.first} {self.last}")
    def apply_raise(self):
        self.pay=int(self.pay+self.raise_amt)
    @classmethod
    def set_raise_amt(cls,amount):
        cls.raise_amt=amount
    @staticmethod    
    def static_methods(day):
        if (day.weekday()==5 or day.weekday()==6) :
            return True
        return False

e1=Employee("Fatema","baig",140)
e2=Employee("Amena","baig",180)

print(Employee.num_of_emps)
e1.fullname()
e2.fullname()
Employee.set_raise_amt(7)
print(e1.raise_amt)
print(e2.raise_amt)
print(Employee.raise_amt)

print("class methods as alternative constructor")
empstr="Baig-Afzal-190000"
new_emp1=Employee.split_String(empstr)
new_emp1.fullname()

print("static methods")
mydate=datetime.date(2024,12,5)
print(Employee.static_methods(mydate))
