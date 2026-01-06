print("Dunder(__)/Magic Methods in python..")
print("__len__")
class Employee:
    name="fatema" 
    def __len__(self): #Dunder
        x=0
        for i in self.name:
            x=x+1
        return x    
    def __str__(self):
        return(f"the name of the employee is {self.name}")

e=Employee()
print(e.name," len :",len(e))    #calling the Dunder method
print(str(e))
class Calculate:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self,cls):
        x=self.a+cls.a
        y=self.b+cls.b
        return Calculate(x,y)
    def display(self):
        print(f"{self.a} + {self.b}i")

c=Calculate(2,3)
d=Calculate(4,5)
c.display()
d.display()
d=d.__add__(c)
d.display()

