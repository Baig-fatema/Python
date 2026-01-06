#oops
class Student:
    college="SBES" #class attribute
    name="anonymous"
    s1=None
    s2=None
    s3=None
    def __init__(self,name,m1,m2,m3):
        print("Constructor called")
        # print(self)
        self.name=name
        self.s1=m1
        self.s2=m2
        self.s3=m3

    def hello(self):
        print("Hello student",self.name)
    
    def Average(self):
        return (self.s1+self.s2+self.s3)//3
    
    # static method
    @staticmethod
    def college(): #class level method dont need self param
        print("SBES College")


        
class Car:
    color="blue"
    brand="BMW"

car=Car()
print(car.brand)
print(car.color)    

print("constructor")

# class and instance attributes
s1=Student("Amena",30,40,55)
print(s1.name)
s1.hello()
print(s1.Average())
s1.college()