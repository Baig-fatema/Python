# lambda functions
square = lambda x:x*x

print(square(5))

# join
a=["haeet","Rohan","Shubham"]
final="-".join(a)
print(final)

# format

a="{} is a good {}".format("Harry","boy")
print(a)

# map filter reduce

l=[1,2,3,4,5]
square=lambda x:x*x

square_list=map(square,l)
print(list(square_list))

def even(n):
    if(n%2==0):
        return True
    return False
lst=filter(even,l)
print(list(lst))

# reduce
def sum(a,b):
    return a+b

from functools import reduce
print(reduce(sum,l))  #return single value

