print("property decorator: ")
class Employee:
    num_of_emps=0
    raise_amt=1.04
    def __init__(self,first,last):
        self.first=first
        self.last=last
        Employee.num_of_emps+=1
    @property
    def Email_change(self):
        return f"{self.first}-{self.last}@gmail.com"
    
    def fullname(self):
        print(f"{self.first}  {self.last}")
        

emp1=Employee("Fatema","Baig")
emp1.fullname()    
emp1.first="Amena"
emp1.Email_change()
emp1.fullname()

