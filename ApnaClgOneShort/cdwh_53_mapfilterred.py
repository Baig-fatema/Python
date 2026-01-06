#importing the reduce
from functools import reduce
print("map , filter and reduce")
print("higher order function: ")
print("map")
def cube(x):
    return x*x*x
print(cube(2))
l=[1,2,4,6,4,3]
# cubes=[]
# for i in l:
#     cubes.append(cube(i))
# print(cubes)
#map function always return a map obj you have to convert that 
#into your desireable type ike list,tuple etc
newl=list(map(cube,l))  #map sequentially iterate over the list,tuple,dict,set
#using map with the lamda function
lst2=list(map(lambda x: x*x*x,l))
print("lst2: ",lst2)
print(newl)
print("filter: it also return the filter obj")
def filter_function(a):
    return a>4
newl=list(filter(filter_function,l))  #return the value oly which are greater than 4
lst2=list(filter(lambda x: x>4,l))
print("lst2: ",lst2)
print(newl) 
numbers=[1,2,3,4,5,6]
sum=reduce((lambda x,y:x+y),numbers)
print(sum)
