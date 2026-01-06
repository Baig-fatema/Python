#finally Always executes
def func1():
    l=[1,2,3,4,5]
    x=0
    i=int(input("Enter the index "))
    try:
        x=l[i]
        print(l[i])
        return x
    except :
        print("Some error Occured")
        return x
    finally:
        print("I am always executed.. even if you return from the function")


ans=func1()
print("use to close the connection and use to close the files")
print("Ans: ",ans)        
        
    

    


