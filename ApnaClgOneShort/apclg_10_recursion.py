print("Recursion in python: ")
print("Function call itself repeatedly: ")
print("WAf to print 10 to 1 using recursion: ")
def series(n):
    if n==0:
        return
    print(n)
    series(n-1)
series(10)
def sumofnum(num):
    if num==5:
        return num
    else:
        return num+sumofnum(num+1)
print("sum of numbers from 1 to 5: ",sumofnum(1))

print("factorial using recursion: ")
def factorial(n):
    if n==1 or n==0:
        return 1
    return n*factorial(n-1)

print("Factorail of 5 is: ",factorial(6))
print("Printing list using the recursion: ")
def print_list(list,index):
    if index==len(list):
        return
    print(list[index])
    print_list(list,index+1)
list=[12,23,14,5,43,43,23,45]
print_list(list,0)    


