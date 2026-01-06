#Excercise
#good morning sir
import time
timestamp =time.strftime("%H:%M:%S")
print(timestamp)
timestamp =int(time.strftime("%H"))
print(type(timestamp))
print(timestamp)
timestamp=time.strftime("%M")
print(timestamp)
timestamp=time.strftime("%S")
print(timestamp)

time1=int(time.strftime("%H"))
if(time1>=0 and time1<12):
    print("Good Morning")
elif(time1>=12 and time1<16):
    print("Good AfterNone")
elif(time1>=16 and time1<16):
    print("Good Evenning")
elif(time1>=19 and time1<=24):
    print("Good Night")
else:
    print("Enter The Right Time")                
