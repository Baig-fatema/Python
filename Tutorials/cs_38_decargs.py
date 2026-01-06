print("Decorators with the Arguments: ")
def prefix_decorator(prefix):
    def decorator_func(original_func):
        def Wrapper(*args,**kwargs):
            print(prefix,"Executed before to call the {}".format(original_func.__name__))
            res=original_func(*args,**kwargs)
            print(prefix,"Executed after the execution of the {}".format(original_func.__name__))
            return res
        return Wrapper
    return decorator_func

@prefix_decorator('TESTING')
def display_func(name,age):
    print("name {}  age {}".format(name,age))

display_func("Fatema",19)    