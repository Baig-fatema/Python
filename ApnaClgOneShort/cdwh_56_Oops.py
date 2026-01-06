print(" Introduction to OOPS: ")
class Person:
    name="fatema"
    occupation="S/w dev"
    networth="100$"
    def Info(self):
        print("Name: ",self.name)
        print("Occupation: ",self.occupation)
        print("Networth: ",self.networth)
#self is the current instance to the class
a=Person()
print(a.name)
print(a.occupation)
print(a.networth)
#changing the name
a.name="Amena"
print("Name:",a.name) 
print("Person name:",Person.name)
a.Info()

print("Constructor in the class")
#help to create an object initialization
class Colleg:
    #defalt
    def __init__(self):
        self.name="ABC"
        self.add="-----"
    #parameterized
    def __init__(self,name,add):
        self.name=name
        self.add=add
    def Info(self):
        print("Name: ",self.name)
        print("Address: ",self.add)

# print("calling the default Constructor: ")
# a=Colleg()
# a.Info()
print("Calling Parameterized Constructor: ")
b=Colleg("SBES","Aurangpura")
b.Info()
print("Python does not support the constructor overloading")

