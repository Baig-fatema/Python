class Employee:
    a=1
    def show(self):
        print("Value of a: ",self.a)

    @classmethod
    def show_classAttr(cls):
        print("Value of class Attribute: ",cls.a)
e=Employee()
e.a=45   #instance value
e.show()
e.show_classAttr()


# Property decorator
class Student:
    a=1

    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    
    @name.setter
    def name(self,value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]
    
    

s=Student()
s.name="fatema Baig"
print(s.fname , s.lname)