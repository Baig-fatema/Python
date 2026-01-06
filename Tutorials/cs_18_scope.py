import builtins
print("Variable scope in python")
print("LEGB : local,enclosing,global,built in")
print("global")
x="global x"
def test():
    global y
    y="local y"
    # x="local x"
    global x
    x="setting the global x"
    print(y)
    print(x)
test()
# print(y)        NameError: name 'y' is not defined
print(y)
print(x)
print("built in scope")
m=min([5,4,3,2])  #min built in
print(m)
print(dir(builtins))
#overriding the built in function
def min(t):
    print(t[0])
min([4,5,6,4]) 
print("Enclosing: ") 
#nested function
# def outer()

def outer():
    x='outer x'
    def inner():
        nonlocal x  #change the outer x
        x="inner x"
        print(x)
    inner()
    print(x)
outer()          
