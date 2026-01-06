
print("file handling: ")
# f=open("practice.txt","r")
# str=f.read()
# print(str)
# f.close()
# f=open("practice.txt","w")
# s="my name is fatema"
# f.write(s)
# f.close()
# f=open("practice.txt","r")
# str=f.read()
# print(str)
# f.close()
# f=open("practice.txt","a")
# s="\n my college SBES College of science"
# f.write(s)
# f.close()
# f=open("practice.txt","r")
# str=f.read()
# print(str)
# f.close()
#read as binary file
# f=open("practice.txt","rb")
# str=f.read()
# print(str)
# f.close()

#you dont need to close the file if you open file using (with)
#it will automaticaaly close the file
with open("practice.txt","a") as f:
    f.write("\nthank you")

with open("practice.txt","r") as f:
    s=f.read()
    print(s)


