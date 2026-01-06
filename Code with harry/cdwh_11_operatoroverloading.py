class Number:
    def __init__(self,n):
        self.n=n
    
    # overloading add
    def __add__(self,m):
        return self.n+m.n
    # overloading mul
    def __mul__(self,num):
        return self.n*num.n
    
    def __sub__(self,m):
        return self.n-m.n
    
    def __truediv__(self,m):
        return self.n//m.n
    
    def __floordiv__(self,m):
        return self.n/m.n

    
n=Number(1)
m=Number(2) 

print(n+m)   
print(n*m)
print(n-m)
print(n//m)    
print(n/m)