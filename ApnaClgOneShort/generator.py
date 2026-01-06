#print fibbonaccie series using generator func
def gen_fib(num):
    x,y=0,1
    for i in range(num):
        x,y=y,x+y
        yield x
fib=gen_fib(5)
for i in fib:
    print(i)
def gen_square(num):
    for i in range(1,num+1):
        yield i*i
s=gen_square(5)
print("Square:")
for i in s:
    print(i)        
# print("printing the square of fibbonacci series: ")
# print(sum(gen_square(gen_fib(5))))




