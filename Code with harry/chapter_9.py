#File IO

# file type : 1. text file 2. Binary file

#f read
f=open("chapter_9_txt.txt")
data=f.read()
print(data)
f.close()

#file write
f=open("chapter_9_txt.txt","w")
wr="I am bad girl"
f.write(wr)
f.close()

#f read
f=open("chapter_9_txt.txt")
data=f.read()
print(data)
f.close()


# append
#f read
f=open("chapter_9_txt.txt","a")
data="\nI am 3rd year student."
f.write(data)
f.close()


#file functions 

f=open("chapter_9_txt.txt")
lines = f.readlines()
print(lines)
f.close()

# with statement

with open("chapter_9_txt.txt") as f:
    print(f.read())


# Practice set 9

with open("poems.txt") as f:
    data = f.read()
    if "star" in data.lower():
        print("Present!")
    else:
        print("Absent") 

for i in range(1,21):
    with open(f"Table_{i}.txt","a") as f:
        for j in range(1,11):
            f.write(f"\n{i} X {j} = {i*j}")

import os
os.rename("old.txt","new.txt")