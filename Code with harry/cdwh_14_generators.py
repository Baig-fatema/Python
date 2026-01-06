# generators use the yeild 

def square_number(n):
    for i in n:
        yield i*i

# generators
my_nums=square_number([1,2,3,4,5,6])

# for i in my_nums:
#     print(i)  

#  using next
print (next(my_nums))
print (next(my_nums))
print (next(my_nums))
print (next(my_nums))
print (next(my_nums))
print (next(my_nums))
# print (next(my_nums)) give error 

# it is easy to implement than the list
# it does not store the the square in 


# square of number using list comprehension
my_nums=[x*x for x in [1,2,4,5,6]]
print(my_nums)

# generator like list comprehension
my_nums=(x*x for x in [1,2,3,4,5,6])  #this return the genertor obj
# <generator object <genexpr> at 0x000001FC7B9B3780>
print(my_nums)
print(list(my_nums))
for i in my_nums:
    print(i)

    #  checking the generator performance

names=["fatema","Amena","afzal"]
major=["CS","IT","Master","Civics"]
import random
def people_management(peoples):
    ans=[]
    for i in peoples:
        person={
            'id':i,
            'name':random.choice(names),
            'major':random.choice(major)
        }
        ans.append(person)  
    return ans  


def peoples_generator(peoples):
    for i in peoples:
        person={
            'id':i,
            'name':random.choice(names),
            'major':random.choice(major)
        }
        yield person



from time import time

print("Using list: ")
t1=time.clock()
people=people_management(100000)
t2=time.clock()


print(f"Time:(after) {t2-t1}")
print("Using generator: ")
t1=time.clock()
people=peoples_generator(100000)
t2=time.clock()


print(f"Time:(after) {t2-t1}")