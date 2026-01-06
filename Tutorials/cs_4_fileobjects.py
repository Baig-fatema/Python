
print("Working with the file objects in python")
# with open('text.txt',"r") as file:
#     print(file.read())
# with open('text.txt',"a") as file:
#     for i in range(0,5):
#         str=input("Enter name: ")
#         file.write(str+"\n")
with open('text.txt',"r") as file:
    print(file.read())    

#with dont need to explicitly close the file it will automatically close the file
print("Redaing the file")
with open('text.txt','r') as file:
    data=file.readlines()
    print(data)
    rd=file.read(10)
    print("Initial characters 100: ",rd)
    print(file.tell())
with open('text.txt',"a") as file:
    file.write("This is the end of the file.")
with open('text.txt',"r") as file:
    print(file.read())          
print("Copying the content:")
with open('text.txt',"r") as rf:
    with open('copy.txt',"a") as wf:
        wf.write(rf.read())
