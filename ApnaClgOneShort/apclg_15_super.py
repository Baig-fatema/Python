print("Super Keyword: ")
class Fruits:
    def __init__(self,type):
        self.type=type
    def detail(self):
        print(self.type," fruit class") 

class Grapes(Fruits):
    def __init__(self,name,type):
        super().__init__(type)  #calling super parent constructor
        self.name=name
        super().detail()    #calling parent method

g=Grapes("Grapes","Sour")
print(g.name)
print(g.type)


print("Class Method")
print("class method is bond to the class and recieve the class as implicit ")

class Person:
    name="xyz"
    def change_name(self,name):
         self.name=name   #it dont change the class attribute
        #it just change the object name
        #ways to change the class Attribute
        # Person.name="Rahul kumar"
        # self.__class__.name="Rahul kumar"
    @classmethod    
    def class_method(cls,name):  #cls a variable that refrencing the class
        cls.name=name
p1=Person()
#p1.change_name("Rahul")
print(p1.name)   #rahul
print(Person.name)  #xyz 
p1.class_method("Amena")
print(Person.name)
print(p1.name)

print("@property decorator")
class Student:
    def __init__(self,chem,math,py):
        self.chem=chem
        self.math=math
        self.py=py
        #self.per=((self.math+self.chem+self.py)/3)

    #property decorator is used to define the new property    
    # def cal_per(self):
    #     self.per=((self.math+self.chem+self.math)/3)
    #insted of creting the separate function we can define property
    @property
    def Percentage(self):
           return ((self.math+self.chem+self.py)/3) 
    
S=Student(90,78,67)
print("Initial Percentage: ",S.Percentage)

#changing the py  marks
S.py=90
print("PErcentage After changing the Physics marks: ",S.Percentage)