print("decorators: it takes a function change that function and return that function")
#creating the decoartor function
def Greet(fx): #fx is function taking the function as an argument
    def modified_fx():
        print("Good Morning ")
        fx()
        print("Thanks for Calling me..")
    return modified_fx  #returning the function 

#using the decorator function
#@ decoratorfunctionname
@Greet
def Hello():
    print("Hello World")
Hello() 
print("Another way of using the decorator function is: ") 
Greet(Hello())
#decorating the function with argument
def Greet2(fx): #fx is function taking the function as an argument
    def modified_fx(*args,**kwargs): #taking the arg of the function 
        # *args take args as an tuple  and **kwargs take the args of function as a dictionary
        print("Good Morning ")
        fx(*args,**kwargs)
        print("Thanks for Calling me..")
    return modified_fx  #returning the function  
@Greet2
def Add(a,b):
    print("add: ",a+b)
print("decorating the function with argument")
Add(2,3)
print("Another way of using the decorator function is: ")
Greet2(Add(5,8))

