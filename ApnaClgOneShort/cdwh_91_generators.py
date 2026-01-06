print("Generators in python :dont store value it generate the value on the fly")
#generator function returns an generator obj
#generators are the easiest way to create the iterator obj
#it produce one valu at a time
#it saves the memory
def my_generator():
    for i in range(5):
        yield i  #dont store the value generate on the flow val
gen=my_generator()
# print(next(gen))        
# print(next(gen))        
# print(next(gen))  
for i in gen:
    print(i)  
def myPower_sum(n):
    for i in range(1,n+1):
        yield i*i  #yield is the generator

sum=myPower_sum(5)

# print(next(sum))  1
# print(next(sum))  4
# print(next(sum))  9
add=0
for i in sum:  #for loop internally call the next function
    add+=i

print("Total sum: ",add)

print("Count down")
def countdown(n):
    print("counting start:")
    while n>0:
        yield n
        n=n-1

count=countdown(10)
for i in count:
    print(i)