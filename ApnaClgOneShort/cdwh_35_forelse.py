print("for Else loop in python: ")
for i in range(5):
    print(i)
else:
    print("Cant Execute for Loop")    #if the condition in for donot match than the else condition will be execute


print("Breaking the for else loop in between:")
for i in range(5):
    if(i==4):
        break #if the loop is break before the condition become false the else will not 
    #execute
    print(i)
else:
    print("Sorry not excuted")    