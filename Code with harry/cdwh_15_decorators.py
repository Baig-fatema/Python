from typing import Any


def outer_func():
    message="hi"

    def inner_func():
        print(message)
    return inner_func()

outer_func()   

# closure
def outer_func(msg):
    message=msg

    def inner_func():
        print(message)

# closure
def outer_func(msg):
    def inner_func():
        print(msg)
    return inner_func

hi_func=outer_func("hi")
by_func=outer_func('Bye')
hi_func()
by_func()

# decorators : it is  a function that takes another function as arg add some functionality to it and return another functions
def decorator_func(original_func):   #taking func as args
    def wrapper_func():
        print("Wrapper executed",original_func.__name__)
        return original_func
    return wrapper_func

@decorator_func
def display():
    print("Rnunning")

display()




# using class decorator

class decorator_Class:
    def __init__(self,original_func):
        self.original_func=original_func

    #  wrapper ]
    def __call__(self, *args, **kwds):
        print("Wrapper function excuting",self.original_func.__name__)
        return self.original_func(*args,**kwds)
    
@decorator_Class    
def display():
    print("Display function running.")

@decorator_Class
def display_info(name,age):
    print(f"name {name}, age {age}")

display_info("fatema",30)

display()