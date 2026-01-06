print("Static methods in python: used when we dont need the instance of the class")
class Math:
    def __init__(self,num):
        self.num=num
    def Addtonum(self,n):
        self.num=self.num+n 
    @staticmethod
    def Add(a,b):
        return a+b 

m=Math(10)
m.Addtonum(5)
print(m.num)
print(m.Add(89,23))      
print(Math.Add(90,5))    