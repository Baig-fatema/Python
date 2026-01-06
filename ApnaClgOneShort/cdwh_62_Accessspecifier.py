print("Access Specifiers ")
print("Public ,private, and protected")
class Employee:
    name="Employee"  #public bydefault
    def __init__(self,role,id):
        self.role=role #public bydefault
        self.__id=id  #private (__)
    #protected (single underscore)    
    _role="worker"
class worker(Employee):
    pass        
a=Employee("SDE",45)
print(a.name)
print(a.role)
# print(a.__id)  private
print(a._Employee__id)  #accessing the indirectly  (this is called the name mangling)
w=worker("Coder",89)
# print(w.__dir__())
print(w._Employee__id)

