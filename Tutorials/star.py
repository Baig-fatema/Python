n = int(input("Enter the number "))
def Pattern(n): 
    for i in range((n//2)):
        for j in range(i,(n//2)):
            print(end=" ")
        print("*"*((i*2)+1))    
Pattern(n)         