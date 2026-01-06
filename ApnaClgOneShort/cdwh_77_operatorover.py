print("Operator Overloading: ")
class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def display(self):
        print(f"{self.real} + {self.img}i")  
    def __add__(self,cls):
        return Complex((self.real+cls.real),(self.img+cls.img))      
c1=Complex(3,4)
c1.display()
c2=Complex(5,6)
c2.display()
c3=c1+c2
c3.display()