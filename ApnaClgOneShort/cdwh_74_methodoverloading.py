print("Method Overriding: ")
class Shape:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def Area(self):
        return self.x+self.y
class Circle(Shape):
    def __init__(self, x):
        super().__init__(x,x)
    def Area(self):
        return 3.14*self.x*self.x    
rec=Shape(4,5)
print("Area: ",rec.Area())
c=Circle(2)
print(c.Area())

