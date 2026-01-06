import os
print("Parsing the multiple file and renaming the multiple file")
os.chdir('C:/Users/DELL/Desktop/demoos/')
print(os.getcwd())
print(os.listdir())
fnum=1
for f in os.listdir():
    # print(f.split("."))
    filename,f_ext1,f_ext2=f.split(".")
    print(filename)
    newname=f"{fnum}_{filename}.{f_ext1}"
    os.rename(f,newname)
    fnum=fnum+1
    