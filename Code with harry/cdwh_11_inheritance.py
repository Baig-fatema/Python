class Employee:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal

    def show(self):
        print(f"Name: {self.name} and Salary is {self.sal}")


class Programmar(Employee):   #single inheritance
    lang="Python"
    def print_lang(self):
        print(self.lang)

class Coder():   #multilevel inheritance
    ide="VSCODE"
    def print_IDE(self):
        print(f"IDE: {self.ide}")


class Manager(Employee,Coder): #multiple inheritance
    company="MS"
    def Comp(self):
        print(self.company)
        


p=Programmar("fatema",0)
p.show()
p.print_lang()

m=Manager("fatema",123)
m.show()
m.Comp()
