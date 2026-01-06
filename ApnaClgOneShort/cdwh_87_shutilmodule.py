import shutil as sh
# print("shutil Module: ")
# print("shutil is inbuilt module in python:")
# print("it helps to work with file and directories")
print(sh.__name__)
#shutil.copy("shutil.py","shutil2.py")# used to copy the file
# print("Copying the folder")
# shutil.copytree("kbbc","kbc game")
print("move")
sh.move("kbbc","kbc game")
print("delete directory")
sh.rmtree("kbc game")
sh.copy2()  #give the meta data of the file
sh.chown() #change the owner of the file


