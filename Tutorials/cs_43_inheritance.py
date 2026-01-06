print("Inheritence in python")
class Employee:
    num_of_emps=0
    raise_amt=1.04
    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay
        Employee.num_of_emps+=1
    def fullname(self):
        print(f"{self.first}  {self.last}")
    def Raise(self,amount):
        self.raise_amt=amount

class Developer(Employee):
    raise_amt=1.9
    def __init__(self, first, last, pay,proglang):
        super().__init__(first, last, pay)
        self.proglang=proglang
    def printInfo(self):
        super().fullname()
        print("Pay : ",self.pay," Language: "+self.proglang)


class Manager(Employee):
    def __init__(self, first, last, pay,employee_list=None):
        super().__init__(first, last, pay)
        if employee_list==None:
            self.employee_list=[]
        else:
            self.employee_list=employee_list

    def Add_Employee(self,emp):
        if emp  not in self.employee_list:
            self.employee_list.append(emp)
    def remove_employee(self,emp):
        if emp in self.employee_list:
            self.employee_list.remove(emp)

    def printlst(self):
        for emp in self.employee_list:
            print(emp.fullname()," --> ")                         
        

e=Employee("Jayshri","Birader",67)
e.fullname()


d1=Developer("Fatema","baig",56,"C++")
d1.fullname()
print(d1.pay)
d1.Raise(4)
print(d1.pay)

# print(help(Developer))

d2=Developer("Roman","Mirza",89,"java")
d2.printInfo()

m=Manager("Fatema","Baig",89000,[d1])
m.Add_Employee(d1)
m.printlst()

print("Is instance: ",isinstance(d1,Developer))

print(isinstance(d1,Employee))

print("subclass: ")
print(issubclass(Manager,Employee))