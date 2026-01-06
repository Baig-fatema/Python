n =int(input("Enter Any number: "))
def Pattern(n):
    odd=int(n/2)
    #print(odd)
    for x in range(odd+1):
        for i in range(n-x):
           print("",end=" ")   
        for z in range(x*2+1):
            print("*",end="")        
        print()           
Pattern(n)                
