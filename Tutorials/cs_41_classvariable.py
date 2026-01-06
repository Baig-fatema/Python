print("Class Variable in python oops")
class Example:
    Role="IT Manager"   #class var
    def Info(self):
        print(self.Role)
        print("changing the class var:")
        # self.Role="Task manger"

    def change():
        Example.Role="HR Manager"    

e=Example()
print(e.Role)
e.Info()
print("After calling the Info")
print(e.Role)
print("Printing the class ")
print(Example.Role)
Example.change()
print(Example.Role)
print(e.Role)
print(e.__dict__)

print(Example.__dict__)

