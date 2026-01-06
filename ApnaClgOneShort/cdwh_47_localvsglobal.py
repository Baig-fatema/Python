print("local vs global variable")
x=4
print(x)
def hello():
    #print("global",x) #not accesible
    #x=6 #local variable
    #changing the globla var
    global x
    x=56
    print("hello harry ")
    print("local: ",x) 
    y=1 #local var
    print("y= ",y)
    global z
    z=90

hello()
print("outside x: ",x)
#print(y)#not accesible
print("Global z: ",z)
