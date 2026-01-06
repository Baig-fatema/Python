print("Walrus operator python 3.8(:= operator)")
print("Assigment within an expression")
a=True
#print(a=False)  error
print("a := ",a:=False) 
numbers=[1,2,3,4,5]

while(n := len(numbers))>0:
    print("n= ",n,numbers.pop())

happy=False
print(happy)
print(happy:=True)

# foods=list()
# while True:
#     food=input("What food do you like: ")
#     if food=="quite":
#         break
#     foods.append(food)
#using walrus operator
foods=list()
while (food:=input("What food do you like :")):
    if (food=="quit"):
        break
    foods.append(food)
print(foods)    


