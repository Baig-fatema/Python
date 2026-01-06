from math import pi
# local scope  
# enclosing scope
# global scope
# Built in Scope
print("local Scope")
def fluent():
    s="siplileran" #local
    print(s)
fluent()
# print(s)    NameError: name 's' is not defined
print("Enclosed Scope:function inside another function")
def func():
    s2="Fatema"
    def funcin():
        print(s2)  #enclosed 
    funcin()
func()    
msg="this is the global scope msg"
def Outer():
    msg="Outer func var"
    def Inner():
        #msg="Inner func var"
        nonlocal msg
        print(msg)
    Inner()
Outer()
print(msg)   

print("Global Scope")
s3="Afzal Baig"  #global
def function1():
    print(s3)
function1()
print(s3)    

msg1="My message is welcome to python"
def function2():
    msg1="This is the inner msg1 var"
    print(msg1)
function2()
print(msg1)
print("Using the global keyword inside the functio to convert local scope to global scope")
#using global keyword
def func4():
    global st
    st="Global Keyword"
    print(st)
func4()
print(st)  #global        

a1="India"
def my_country():
    global a1
    a1="France"  #chanig the global var

my_country()
print(a1)    

print("Built in Scope in python:")
#pi =Global pi var
pi="Global pi Variable"
def var_pi():
    pi="Outer Variable Pi"
    def Inner():
        pi="Inner var Pi"
        print(pi)
    Inner()
var_pi()
print(pi)  


       


