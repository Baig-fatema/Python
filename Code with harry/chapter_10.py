class Programmer:
    company="Microsoft"
    def __init__(self,name,sal,age):
        self.name=name
        self.age=age
        self.sal=sal

    def print_Info(self):
        print(self.company,self.name,self.age,self.sal)

p=Programmer("Harry",12000,19)
p.print_Info()


import math
class Calculator:

    def __init__(self,num):
        self.square=num*num
        self.cube=num*num*num
        self.sqrt=math.sqrt(num)

c=Calculator(5)
print(f"Square: {c.square} Cube: {c.cube} Square root: {c.sqrt}")    

class Demo:
    a=4

o=Demo()
print(o.a)
o.a=10
print(o.a)  #instance atrribut
print(Demo.a)  #Class Attribute not change

Demo.a=90 #changing tha class attribute
print(Demo.a)
