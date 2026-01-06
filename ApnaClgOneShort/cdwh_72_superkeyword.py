print("Super Keyword: ")
print("Calling the parent class method from the child class")
class ParentClass:
    def __init__(self,name,id):
        self.id=id
        self.name=name
    def PArent_method(self):
        print("this is the Parent Class")

class ChildClass(ParentClass):
    def __init__(self, name, id,sal):
        super().__init__(name, id)
        self.sal=sal
    def PArent_method(self):
        print("Fatema")
        super().PArent_method()
    def child_method(self):
        print("Child Method")
    def Info(self):
        print(f"name={self.name} id={self.id} Sal={self.sal}")    
ch=ChildClass("Fatema",90,45000)
ch.PArent_method()
ch.child_method()
ch.Info()