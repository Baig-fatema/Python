def Square(nums):
    res=[]
    for i in nums:
        res.append(i*i)
    return res

nums=[1,2,3,4,5]
print(Square(nums))

def Squaregen(nums):
    for i in nums:
        yield(i*i)
print("Generators")
ans=Squaregen(nums)
for i in ans:
    print(i)

print("List Comprehension")
my_nums=[x*x for x in [1,2,3,4,5]]
print(my_nums)


