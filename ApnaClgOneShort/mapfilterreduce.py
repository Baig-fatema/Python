import functools
print("map filter Reduce in python: ")
print("map() function : take another function as parameter and return the objetc")
print("filter() : reduce the size of the code it always has the condition")
print("reduce() : returns a single value ")
print("Map")
def adds(a):
    return a+a
l=[1,2,3,5]
m=map(adds,l)
for i in m:
    print(i)

l=[1,2,3,4,5]
ob=map((lambda a: a*a),l)
print(list(ob))

s="fatema"
newstr=map((lambda s:s.upper()),s)
print("Upper:",list(newstr))
print("Filter : ")
def right(num):
    if num>5:
        return num
l=[45,6,3,2,1,6]
greater=filter(right,l)
print(list(greater))   
#lamda
great=filter(lambda x:x>5,l)
print(list(great)) 
def veggies(veg):
    if veg.__contains__('e'):
        return veg

vegitables=["beetroot","tomato","Gingetr"]
econtains=filter(veggies,vegitables)
#veg which contains the e
print(list(econtains))   

print("reduce: ")
#import function tools
l=[10,20,34,20]
add=functools.reduce((lambda x,y:x+y),l)
print(add)
mul=functools.reduce((lambda x,y:x*y),l)
print(mul)
