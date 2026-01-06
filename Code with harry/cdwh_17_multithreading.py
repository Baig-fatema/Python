import threading
import time
def func(seconds):
    print(f"Sleeping for {seconds}")
    time.sleep(seconds)

time1=time.perf_counter()
# func(3)
# func(2)
# func(4)    

# concurrent execution using thread

t1=threading.Thread(target=func,args=[4])
t2=threading.Thread(target=func,args=[3])
t3=threading.Thread(target=func,args=[5])

t1.start()
t2.start()
t3.start()
print("Complete execution")
time2=time.perf_counter()
print("Total Execution time: ",(time2-time1))