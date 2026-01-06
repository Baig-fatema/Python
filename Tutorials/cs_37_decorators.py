from typing import Any


print("decorators")

def Outer_functions(msg1):
    msg=msg1
    def Inner_functions():
        print(msg)
    return Inner_functions

# myfunc=Outer_functions()    
# myfunc()
# myfunc()
# myfunc()

hifunc=Outer_functions("hii")
byfunc=Outer_functions("bye")
hifunc()
byfunc()

def decorator_function(original):
    def Wrapper_finc():
        return original()
    return Wrapper_finc

def display():
    print("This is the Display functions: ")

decorated_dis=decorator_function(display)
decorated_dis()

def dec(org_func):
    def wrapper():
        print(f"{org_func.__name__} function excuted before any other functions get excuted")
        return org_func()
    return wrapper

@dec
def display2():
    print("this is the dislay functions: ")

display2()    

print("Passing the parameters to the decorators ")
def details(originalfunc):
    def wrapper(*args,**kwargs):
        return originalfunc(*args,**kwargs)
    return wrapper
@details
def info(name,age):
    print(f"Name :{name}   Age:{age}")

info("Fatema",19) 
print("Decorator Class")
class decorator_class:
    def __init__(self,original_func):
        self.original_func=original_func

    def __call__(self, *args, **kwds):
        print("Call methos excuted this before {}".format(self.original_func.__name__))
        self.original_func(*args,**kwds)

@decorator_class
def classdisplay(name,age):
     print(f"Name :{name}   Age:{age}")

classdisplay("Amena",90)     



































