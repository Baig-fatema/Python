print("Lambda function : creating the var of the function")
def Sum(x):
    return x+5

#funname= lamda parameter : return value
sum = lambda x: x+5
print(Sum(5))
print(sum(10)) #calling the lamda function

sqr=lambda n: n*n
print("Sqaure (2):",sqr(2))

cube=lambda n: n*n*n
print("Cube: 3",cube(3))
#multiple value in lambda
avg=lambda a,b,c: (a+b+c)/3
print("avg of 1,2,3: ",avg(1,2,3))
#passing function as an argument to another function
x=2
def Apply(fx,val):
    return 6+fx(val)
ans=Apply(lambda x: x*x*x,3)
print("Apply :",ans)


