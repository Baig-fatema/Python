print("dir __dict and help methods in python")
print("used for Object introspection ")
print("dir: returns all the mrthods,attribute and dunder methods related to the list.")
x=[1,2,3]
print(dir(x))
print(x.__add__)
print(x.reverse)
print("__dict__")
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
p=Person("fatema",19)
print(p.__dict__)  #return all the attribute of the class set using the self as the dict       
print("help methods")
print(help(str))
print(help(Person))