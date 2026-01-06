print("Enumerate function in python: ")
marks=[45,67,89,90,78,56,86,90,45,67]
# index=0
# for m in marks:
#     print(m)
#     if(index==3):
#         print("at third position.")
#     index+=1

for index,m in enumerate(marks):
    print(m)
    if(index==3):
        print("at third position.")
    

print("start attribute in enumerate: ")
for index,m in enumerate(marks, start=1):  
    print(m)
    if(index==3):
        print("at third position.")