print("special methods or magic methods")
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

    def __repr__(self):
        return "Employee('{}','{}','{}')".format(self.first,self.last,self.pay)

    def __str__(self):
        return "'{}' '{}'".format(self.first,self.last)
    def __add__(self,cls):
        return self.pay+cls.pay
    def __len__(self):
        return len(self.first)

    

e1=Employee("Fatema","Baig",90000)
e2=Employee("Amena","Baig",8000)
print(len("test"))

print('test'.__len__())

print(repr(e1))
print(str(e1))

print(e1+e2)
print("Length of first name")
print(len(e1))