print("   FILE HANDLING         ")
print("readline")
f=open("practice.txt","r")
# while True:
#     line=f.readline()
#     print(line)
#     if not line:
#         break
f.close()
f=open("practice.txt","a")
print("write lines: ")
lst=["Fatema is \n good girls","amena is \n bad girl","\n roman","\n sofiyan"]
for i in lst:
    f.writelines(i)
f.close()
f=open("practice.txt","r")
while True:
    line=f.readline()
    print(line)
    if not line:
        break   
f.close()     


