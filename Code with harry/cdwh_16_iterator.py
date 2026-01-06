# iterable and iterators
# iterable menas something that we can loop over ex list, set 
nums=[1,2,3,4]
for n in nums:
    print(n)


# __iter__() dunder method 
print(dir(nums))

# iterator: it is object with state to know where to get next value
# print(next(nums))
# it give error no next method
print("iterator")
# making iterator
i_nums=nums.__iter__()
print(i_nums)
print(dir(i_nums))
# print(i_nums.__next__())
# print(i_nums.__next__())
# print(i_nums.__next__())
# print(i_nums.__next__())
for i in i_nums:  #iterators also iterable
    print(i)

    # in iterator yo can only go next no back tacking is available

    