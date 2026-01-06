print("seek or Tell function in python file handling: ")
print("seek")
print("you want to edit the 6th char of file ")
f=open("practice.txt","r")
print("type: ",type(f))
str=f.read()
#reading the only initial 5 charater of file
f.seek(10) #reading from 10th char 
data=f.read(5) #reading the 5 char from the 10th char
print("initila 5 chars: ",data)

print("tell:") #this tell you up to which char or index you seek the file
t=f.tell()
print(t)
print("truncate: ")
print("")
f.close()



