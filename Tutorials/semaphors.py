import threading
import time

semp=threading.Semaphore()
def my_funct():
    semp.acquire()
    time.sleep(1)
    print(threading.current_thread().name)
    print("Initial the semaphor: ",semp._value)
    time.sleep(1)
    semp.release()
    print("releasing the semaphor: ",semp._value)

t1=threading.Thread(target=my_funct)
t2=threading.Thread(target=my_funct)

time1=time.time()
t1.start()
t2.start()
t1.join()
t2.join()
time2=time.time()
print("Time: ",time2-time1)