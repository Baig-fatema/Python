import os
from datetime import datetime
print("OS module in python")
print(dir(os))
print(os.getcwd())
os.chdir('c:/Users/DELL/Desktop/')
print(os.getcwd())
# os.mkdir('os-demo')
# os.makedirs('osdemo2/osdemo1')
os.chdir("E:/pythonprog/Tutorials/")
print(os.getcwd())
os.chdir('c:/Users/DELL/Desktop/')
print(os.getcwd())
#deleting the directory
# os.removedirs('osdemo2/osdemo1')
print("renaming the folder")
# os.rename('os-demo','demoos')
t=(os.stat('demoos').st_mtime)
print(datetime.fromtimestamp(t))
print(os.environ.get('HOME'))
# print(os.environ())
os.chdir("E:/pythonprog/Tutorials/")
with open('text.txt',"w") as file:
    file.write("This is my text File")
with open('text.txt',"r") as file:
    print(file.read())    
file=open('text.txt',"a")
print(os.path.isfile(file))


