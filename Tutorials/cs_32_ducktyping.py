# duck typing (EAFP): easier to ask for forgiveness permission
class Duck():
    def quack(self):
        print("Quack Quack")
    def fly(self):
        print("flt,fly")
class Person():
    def qauck(self):
        print("Person's Quack")
    def fly(self):
        print("Person's Fly")

def Quack_and_fly(thing):
    # not duck typed(non pythonic)
    if isinstance(thing,Duck):
        thing.quack()
        thing.fly()
    else:
        print("This is should be an instance of the DUCK class")

# LBYL
# check before running the class obj is there the function in the that
# class is present or not 
# if present than check is that callable 
# if callable than call it
class abc:
    def info(self):
        print("Information")
    # private fly'
    def __fly(self):
        print("This is fly in info not callable")    
def LBYL(thing):
    if hasattr(thing,'quack'):
        if callable(thing.quack):
            thing.quack()
        else:
            print("Not Callable")
    else:
        print("Dont have an attribute")

    if hasattr(thing,'fly'):
        if callable(thing.fly):
            thing.fly()
        else:
            print("not callable")
    else:
        print("Dont have an attribute")
def EAFP(thig):
    try:
        thig.fly()
        thig.quack()
    except Exception as e:
        print(e)            

d=Duck()
Quack_and_fly(d)
print("Object 2: ")
p=Person()
Quack_and_fly(p)
print("LBYL (look before you leave): non pythonic way")
LBYL(d)
print("ABC class")
i=abc
LBYL(i)

print("EAFP: ")
print("Exisit")
EAFP(d)
print("not Exist: ")
EAFP(i)

print("working with dictionary usig the LBYL and EASF")

pear={
    "name":"fatema",
    "age":19
}
print("LBYL dict")
if 'name' in pear and 'age' in pear:
    print(pear["name"],"   ",pear["age"])
else:
    print("Key not present: ")

print("EAFP")
try:
    print(pear["name"],"  ",pear["age"])
except Exception as e:
    print(e)    


mylist=[1,2,3,4,5]
if len(mylist)>=6:
    print(mylist[6])
else:
    print("Index not present") 

try:
    print(mylist[6])
except Exception as e:
    print(e)


