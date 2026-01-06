import threading
from pprint import pprint
import time
def func():
    time.sleep(2)
    print("Welcome from func",threading.current_thread().getname())

x=threading.Thread(target=func)
x.start()
x.join()
print("This is the after fun ",threading.current_thread().getName())
square_list=[]
def calc_sqr(v):
    res= v*v
    print("square of ",v," = ",res)
lst=[1,2,3,4,5]
for i in lst:
    obj =threading.Thread(target=calc_sqr,args=(i,))
    obj.start()
    obj.join()
    square_list.append(obj)

print(square_list)

def greeting():
    for i in range(6):
        print("Hello")
        time.sleep(1)


def greeting_2():
    for i in range(6):
          print("World")
          time.sleep(1)

start_time=time.time()
# greeting()
# greeting_2()
t1=threading.Thread(target=greeting)
t2=threading.Thread(target=greeting_2)
t1.start()
t2.start()
t1.join()
t2.join()



end_time=time.time()
print("Start : ",(end_time-start_time))
