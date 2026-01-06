print("Getters and Setters in python")
class Myclass:
    def __init__(self,val):
        self.val=val
    def show(self):
        print(f"Value is {self.val}")
    @property   
    def ten_value(self):
        return 10*self.val    
    @ten_value.setter  #setter
    def ten_value(self,newval):
        self.val=newval/10

obj=Myclass(234)
obj.show()
print("Value: ",obj.val)
#obj.ten_value=67  #cant set
print(obj.ten_value)
obj.ten_value=67
obj.show()


