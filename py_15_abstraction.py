class Car:
    def __init__(self):
        self.acc=False
        self.brk=False
        self.clutch=False

    def start(self):
        self.acc=True
        self.clutch=True
        self.brk=True
        print("Car started")


class Account:
    def __init__(self,bal,accno):
        self.bal=bal
        self.accno=accno

    def Debit(self,amount):
        if(self.bal<amount):
            print("Insufficient balance")
            return   
        self.bal-=amount
        print(amount,"Debited")

    def Credit(self,amount):
        self.bal+=amount
        print(amount,"Credited")

    def getBalance(self):
        print("Balance",self.bal)  
car1=Car()
car1.start()

acc=Account(10000,1234)
print(acc.accno)
print(acc.bal)

acc.Debit(1000)
acc.getBalance()
acc.Credit(3000)
acc.getBalance()