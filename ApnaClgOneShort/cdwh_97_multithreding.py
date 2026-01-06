import threading
import time
print("MULTI THREADING IN THE PYTHON")
#threads are light weight
#thread are small and share one cpu for multiple task
#parallel execution
def func(seconds):
    time.sleep(seconds)
    print(f"sleeping for {seconds} seconds")
# time1=time.perf_counter()    
# func(4)      #taking the required time
# func(2)    
# func(3)  
# time2=time.perf_counter()
# print("time: ",time2-time1)  
#concurrent execution
t1=threading.Thread(target=func,args=[4])
t2=threading.Thread(target=func,args=[2])
t3=threading.Thread(target=func,args=[1])
#counting the time
time1=time.perf_counter()
t1.start()
t2.start()
t3.start()

t1.join()  #wait until t1 not execute
t2.join()
t3.join()
time2=time.perf_counter()
print("time: ",time2-time1)

def stop(n):
    print("stop",end="")
    for i in range(n):
        time.sleep(0.3)
        print(".",end=" ")

thr1=threading.Thread(target=stop,args=[5])
thr1.start()
