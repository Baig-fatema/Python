import os
print("File I/O")
print("file opr: write,read,close,delete,append")
print("Type of file")
print("1.Text File: .txt,.docx, .log ")
print("2. Binary File: .mp4, .mov, .png, .jpeg")

print("File Operations: ")
print("1. Open the File")
#syntax
#""" f= open("File_path","mode")"""
#mode r: read, W: write ,a : Append , default is the read mode
f=open("demo.txt","r")
data=f.read() # reading the content of the file
print(data)
f.close() #close the File
f=open("demo.txt","w")  # deleting the existing data and adding new data
data="this is new added data in this file"
f.write(data)
f.close()
print("Append mode: add at the end")
f=open("demo.txt","a")
data="\n Hello the reader"
f.write(data)
f.close()

print("Opening the file in r+w")
f=open("demo.txt","r+")
data=f.readline()  #reading the single line
print(data)
f.close()

f=open("sample.txt","w")
f.write("This is the sample txt file.")
f.close()

f=open("sample.txt","r+")  #overide the exisiting the file
f.write("\n This is the next data added")
data=f.read()
print(data)
f.close()

print("with syntax")
with open("demo.txt","a+") as f:
    f.write("this is with syntax")
    data=f.read()
    print(data)

print("Deleting the file: you have to use module to delete the file for this you have to import module os")
#os.remove("file path")
os.remove("sample.txt")

print("Practice question : ")
f=open("practice.txt","a+")
f.write("Hi everyone\nwe are learning the File I/O\nusing Java.\nIlike programming in Java.")
f.close()

f=open("practice.txt","r")
print(f.read())
f.close()

print("WAP to replace all the occurence of java with python")
f=open("practice.txt","r")
data=f.read()
newdata=data.replace("Java","python")
print(newdata)

with open("practice.txt","w") as f:
    f.write(newdata)

print("search if the word leaning exist in the file or not: ")
with open("practice.txt","r") as f:
    data=f.read()
    if(data.__contains__("learning")):
        print("Word Exsist......")    
    else:
        print("not Found.")


print("Find the line number in which the word learning occure first")
line=1
word="learning"
with open("practice.txt","r") as f:
    data=True
    while data:
        data=f.readline()
        if(word in data):
            print("Line number : ",line)
            break
        line+=1

print("WAP from a file containing the numbers separated by comma print the count of even numbers: ")
with open("demo.txt","w") as f:
    data=f.write("1, 2, 45, 55, 86, 76")
    
with open("demo.txt","r") as f:
    data=f.read()
    print(data) 

    num=""
    numbers=[]
    for i in range(len(data)):
        if(data[i]==","):
            print(int(num))
            numbers=data.split(",")
            num=""
        else:
            num+=data[i]

print(numbers)
count=0
for val in numbers:
    if(int(val)%2==0):
        count+=1

print("Total numbers of even numbers: ",count)        


