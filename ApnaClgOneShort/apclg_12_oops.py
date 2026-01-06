print("OOPS in python: ")
print("class is the blue print for the object")
print("Object is the instance of the class")
class Student:  #definig the class
    name="fatema"

#creating the object of the class
obj=Student()
print("Name: ",obj.name)
print("Type: ",type(obj))


class Car:
    color="blue"
    brand="mercedees"
car1=Car()
print(car1.color)    
print("Brand: ",car1.brand)

print("constructors : (init function ) invoke automatically invoked when the obj of the class is created")
class Demo:
    def __init__(self):  #default
        print("default construcotr: ")
    #parameterized constructor
    def __init__(self,fullname):  #self is refrence of the same class compulsory
        self.name=fullname  #automaticaaly create the name data memeber
        print("Adding the new student..")
   

d=Demo("Mirza Roman")
print(d.name)
print(d.name)
d2=Demo("Arjun")
print(d2.name)
print("Attributes ")
print("Class Attribute: ")
print("obj . Attribute")
class Info:
    name="XYZ"
    def __init__(self,name,company):
        self.name=name
        self.company=company
    #methods in the class
    def print_Info(self):
        print("Name of Employee: ",self.name)
        print("Company: ",self.company)        
    

i=Info("fatema","wipro")
print(i.name)
print(i.company)
#calling the class member
i.print_Info()

print("Question: create student claass that takes the name and marks of 3 student as argument in constructor then create method tho print the average")
class Stud:
    def __init__(self,name,m1,m2,m3):
        self.name=name
        self.m1=m1
        self.m2=m2
        self.m3=m3
    def avg(self):
        av=(self.m1+self.m2+self.m3)/3
        return av

s=Stud("fatema",40,50,30)
av=s.avg()
print("Average of marks is: ",av)        
s.name="Amena" #cahnaging the att value









