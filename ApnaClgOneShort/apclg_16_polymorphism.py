print("Polymorphism: ")
print("1. Operator Overloading")
print(" + : (add) \n   + : Concatinatio")
print("Add: ",1+2)
print("Concatination: ","Apna"+"College")
print("List merging")
print([1,1,2,3]+[4,56,76,3])

#print(1+"787")  #type error
print("Explicit Overloading: ")
print("Printing the Addition Complex number : ")
# 1+ 2j  -->  1real  j-->imaginary
class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def show_number(self):
        print(self.real,"i +",self.img,"j")
    def add(obj1,obj2):
        newreal=obj1.real+obj2.real
        newimg=obj1.img+obj2.img
        return Complex(newreal,newimg)  
    #use dundur function
    def __add__(obj1,obj2):
          newreal=obj1.real+obj2.real
          newimg=obj1.img+obj2.img
          return Complex(newreal,newimg)  
    #defingint the minus logic using the dunder function
    def __sub__(obj1,obj2):
          newreal=obj1.real-obj2.real
          newimg=obj1.img-obj2.img
          return Complex(newreal,newimg)  
        
num1=Complex(1,3)
num1.show_number()
num2=Complex(4,6)
num2.show_number()
print("_____________")
#dunder function (__)  :already defined in python
num3=num1.add(num2)
num3.show_number()

#calling the dundur function
num4=num1+num2
num4.show_number()
print("Subtaction of complex number using the dunder function")
num5=num2-num1
num5.show_number()

print("question")
class Circle:
     def __init__(self,radius):
          self.radius=radius
     def Area(self):
          self.area=self.radius*self.radius*3.14 
          return self.area
     def Parimeter(self):
          self.perimeter=self.radius*self.radius*2*3.14
          return self.perimeter    
c=Circle(21)
print("Area: ",c.Area())
print("Parimeter: ",c.Parimeter())
print("Q2  -> Employee Class")
class Employee:
     def __init__(self,role,dept,sal):
          self.role=role
          self.dept=dept
          self.sal=sal
     def showdetails(self):
          print("Role: ",self.role)
          print("Department: ",self.dept)
          print("Salary:",self.sal)
class Engineer(Employee):
     def __init__(self, role, dept, sal,name,age):
          super().__init__(role, dept, sal)
          self.name=name
          self.age=age
     def show(self):
          print("Name: ",self.name)
          print("Age: ",self.age)
          super().showdetails()
          
                          
emp=Employee("SDE","Computer","45000")
emp.showdetails()          
           
eng=Engineer("Engineer","Software",56000,"Elon musk",45)
eng.show()    

print("Q3.  Order Class: ")
class Order:
     def __init__(self,name,price):
          self.name=name
          self.price=price
     #definde gt(dreater than undur function)
     def __gt__(order1,order2):
          return order1.price>order2.price

     def __lt__(order1,order2):
          return order1.price<order2.price      


order1=Order("Chips",20)
order2=Order("Tea",30)    
print(" Greater than  ",order1>order2)           
print(" Less than  ",order1<order2)  
         