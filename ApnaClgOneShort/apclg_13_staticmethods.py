print("Static methods :")
print("Static methods are that methods which dont use the self parameter")

class SDemo:
    @staticmethod  #decorator
    def college():
        print("this is the college static method")

#calling the static method
SDemo.college()#using class name
s=SDemo()
s.college() #using the class obejt

print("4 pillars of oops")
print("1.Abstraction")
print("2.Encapsulation")
print("3.Inheritance")
print("4.Polymorphism")
print("Abstraction: ")

print("hiding the implementation details of a class and only showing the essential part")

class Car:
    def __init__(self):
        self.acc=False
        self.brk=False
        self.clutch=False
    def start(self):
        self.clutch=True
        self.acc=True
        print("Car Started")

car1=Car()
car1.start()
print("2. Encapsulation: data and related functions are binding together in the sinlge unit")

print("Question")
class Account:
    def __init__(self,bal,accno):
        self.bal=bal
        self.accno=accno
    def debit(self):
        amount=int(input("Enter the amount you want to debit: "))
        if amount<=self.bal:
            self.bal=self.bal-amount
            print("Amount is debited")
        else:
            print("Not sufficient balance")
    def Credit(self):
        amount=int(input("Enter the amount you want to Credit: "))
        self.bal=self.bal+amount
        print("Amount is credited")
    def print_info(self):
        print("Account no: ",self.accno)
        print("Balance: ",self.bal)  
    def get_bal(self):
        return self.bal

bk=Account(3000,"12345")
bk.print_info()
bk.debit()
amount=bk.get_bal()
print("After debiting : ",amount)
bk.Credit()
amount=bk.get_bal()
print("after Crediting : ",amount)
bk.print_info()          
















