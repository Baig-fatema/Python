# multilevel and super keyword
class Employee:
    def __init__(self):
        print("Employee Constructor")
    a=1

class Programmar(Employee):
    def __init__(self):
        super().__init__()
        print("Programmer Constructor")
    b=2

class Manager(Programmar):  #multilevel inheritance
    def __init__(self):
        super().__init__()
        print("Mnanger Constructor")
    c=3

o=Employee()
print(o.a)

e=Programmar()
print(e.a)
print(e.b)

m=Manager()
print(m.a,m.b,m.c)

