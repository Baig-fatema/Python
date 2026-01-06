class TDvector:
    def __init__(self,i,j):
        self.i=i
        self.j=j
    def show(self):
        print(self.i,self.j)
class THDvector(TDvector):
    def __init__(self, i, j,k):
        super().__init__(i, j)
        self.k=k
    def show(self):
        super().show()
        print(self.k)
        

Thd=THDvector(12,2,3)
print(Thd.i,Thd.j,Thd.k)        
Thd.show()

class Animals:
    pass

      
class Pets(Animals):
    pass

class Dog(Pets):
    
    @staticmethod
    def Bark():
        print("BHOOBHOO")

d=Dog()
d.Bark()


class Employee:
    def __init__(self,sal,increament):
        self.sal=sal
        self.increament=increament

    @property
    def salIncr(self):
        return f"Salary after Increament is {self.sal+((self.sal*self.increament//100))}" 
    
    @salIncr.setter
    def salIncr(self,salary):
        self.increament=((salary/self.sal)-1)*100

e=Employee(100,20)
print(e.salIncr)
print(e.increament)

class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img

    def __add__(self,comp):
        return f"{self.real+comp.real} + {self.img+comp.img}i"
    
    def __mul__(self,comp):
        return f"{self.real*comp.real} + {self.img*comp.img}i"

c1=Complex(2,3)
c2=Complex(4,5)

print(c1+c2)
print(c1*c2)