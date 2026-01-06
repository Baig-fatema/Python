print("single Inheritance: ")
class Animal:
    def __init__(self,name,species):
        self.name=name
        self.species=species
    def make_sound(self):
        print("Animal Sound..") 
class Dog(Animal):
    def __init__(self, name, species):
        super().__init__(name, species) 
    def make_sound(self):
        print("Barks...")
d=Dog("Dog","Animal")
d.make_sound()
p=Animal("ani","Animelia")
p.make_sound() 
print("Multiple Inheritance")           
class Employee:
    def __init__(self,name):
        self.name=name
    def show(self):
        print(f"the Name is {self.name}")            
class Dancer:
    def __init__(self,dancename):
        self.dancename=dancename
    def show(self):
        print(f"the dance is {self.dance}")     
class DancerEmployee(Employee,Dancer):
    def __init__(self, name,dance):
        self.name=name
        self.dancename=dance
    def show(self):
       super().show()
a=DancerEmployee("shivaani","Kathak")
a.show()
print("Multilevel inheritance: ")
class Animal1:
    def __init__(self,name,species):
        self.name=name
        self.species=species
    def Showdetails(self):
        print(f"Name={self.name}  Species={self.species}")

class Dog1(Animal1):
    def __init__(self, name, species,color):
        super().__init__(name, species)  
        self.color=color
    def Showdetails(self):
         super().Showdetails()
         print("Color=",self.color)
class Goldseeker(Dog1):
    def __init__(self, name, species, color):
        super().__init__(name, species, color)
    def Showdetails(self):
        return super().Showdetails()

gd=Goldseeker("Tommy","Pursian","Black")
gd.Showdetails()                 

              


