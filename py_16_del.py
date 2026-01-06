#del deleting the obejct

class Student:
    def __init__(self,name):
        self.name=name

s=Student("fatema")
print(s.name)
del(s)
# print(s.name)           ^
# NameError: name 's' is not defined

# private var
class Account:
    def __init__(self,accno,password):
        self.accno=accno
        self.__password=password  #private var (__)

    def ReserPass(self,password):
        self.__password=password
        print(self.__password)


acc=Account(1234,1012)
print(acc.accno)
# print(acc.password)

acc.ReserPass(345598)

        