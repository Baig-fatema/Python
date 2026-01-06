def position(str,substr):
    l=len(substr)
    for i in range(len(str)):
        temp=str[i:l]
        print(temp)
        if(substr==temp):
            print("Substring present at : ",i+1)
            break
        l=l+1    
    
str="Fatema"
print(str)
substr="tema"
position(str,substr)
