print("del Keyword in python: ")
class Student:
    def __init__(self,name):
        self.name=name
s1=Student("fatema")
print(s1)  
del s1  #delting the object
#print(s1)        #error 

s2=Student("amena")
print(s2.name)
#delting the attribute
del s2.name
# print(s2.name) #give error

print("Private keyword: ")
class Account:
    def __init__(self,aacno,passw):
        #private __ (two underscore)
        self.__aacno=aacno
        self.__passw=passw
    def detail(self):
        print(self.__aacno)
        print(self.__passw)    

acc1=Account("1234","abcde")
#print(acc1.aacno)
#print(acc1.passw)#not accessible out side of class beacuse private

acc1.detail()  

print("private method")
class Person:
    #priavte att
    __name="axp"
    def __hello(self,name):
        self.__name=name
        print("hello ",self.__name)
    def welcome(self):
        self.__hello("fatema")

 
p1=Person()
#print(p1.__name)    
p1.welcome()

print("Inheritance: ")
class Car:
    colo="black"
    @staticmethod
    def start():
        print("Car Started")
    @staticmethod
    def Stop():
        print("Car Stop")

class ToyotaCar(Car):
    def __init__(self,name):
        self.name=name

c=ToyotaCar("toyota")     
print(c.name)   
print(c.colo)
c.start()
c.Stop()

print("Types of Inheritance: ")
print("1. Single")
print("Multilevel")
print("Multiple")

print("2. Multilevel: ")
class Grandpa:
    eyecolor="brown"
    def walk(self):
        print("can Walk")

class Father(Grandpa):
    haircolo="black"
    def Dance(self):
        print("Can Dance")

class Son(Father):
    skin="fair"
    def Sing(self):
        print("Son can Sing...")

s=Son()
print(s.eyecolor ,": Eye Color from Grandpa ")
print(s.haircolo," : Hair Color from Father.")
print(s.skin," : Skin Color")
s.walk()
s.Dance()
s.Sing()

print("3. Multiple Inheritance : inheriting multiple class at a time")

class A:
    vara="welcome to class A"
class B:
    varb="Welcome to class B"
class C(A,B):
    varc="Welcome to class C"

c1=C()
print(c1.vara)
print(c1.varb)
print(c1.varc)





