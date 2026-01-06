try:
    with open('Table_1.txt') as f1,open('Table_2.txt') as f2,open('T_3.txt') as f3:
        print(f1.read())
        print(f2.read())
        print(f3.read())
except Exception as e:
            print("No file found")

l=[1,2,3,4,5,6,7,8,9]
for index,i in enumerate(l):
    if(index==2 or index==4 or index==6):
              print(i)            

# list comprehension
lst=[1,2,3,4,5,6,7,8,9,10]
n=5
mul=[n*i for i in lst]
print(mul)