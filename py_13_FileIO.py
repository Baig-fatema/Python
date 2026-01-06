#file oeprations

f=open("abc.txt","r")
print(f.read() ,type(f.read()))

f=open("abc.txt","w") #overwrite
f.write("I am amena")

f=open("abc.txt","r")
print(f.read() ,type(f.read()))

f=open("abc.txt","a") #append
f.write("My age is 25 \nI am married")

f=open("abc.txt","r")
print(f.read())
print(f.readline()) #read on line

f=open("sample.txt","w")
f.write("This is sample file")

f=open("sample.txt","r+") #read and over write
f.write("abc")
print(f.read())


f.close()

#with keyword

with open("abc.txt","r") as f:
    print(f.read())


#deleting a file
import os

os.remove("sample.txt")

with open("challange.txt","w") as f:
    f.write("We are learning the python\npython File io topics\ninbuilt data")
data=" "
with open("challange.txt","r") as f:
    data=f.read()
    data=data.replace("python","java")
 
with open("challange.txt","w") as f:
    f.write(data)

