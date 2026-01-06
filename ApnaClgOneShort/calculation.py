def Add(a,b):
    return a+b
def Mul(a,b):
    return a*b
def Sub(a,b):
    return a-b
def Div(a,b):
    return a/b
def Pow(num,p):
    return num**p
def isPrime(n):
    if n>1:
        for i in range(2,n):
            if (n%i==0):
                print(f"{n} is not the Prime number")
                break
        else:
            print(f"{n} is Prime number")

