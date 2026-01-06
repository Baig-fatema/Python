import threading
import time
sem=threading.Semaphore(value=0)
order_num=0
def palce_order():
    print("Order Placed")
    sem.acquire()
    print("calculating the order number is:",order_num)

def preparing_order():
    global order_num
    time.sleep(3)
    order_num+=1

    print("preparing order: ",order_num)
    sem.release()

for i in range(6)    :
    t1=threading.Thread(target=palce_order)
    t2=threading.Thread(target=preparing_order)

    t1.start()
    t2.start()
    t1.join()
    t2.join()

semb=threading.BoundedSemaphore(1)  
semb.acquire()
print(semb._value)
semb.release()
# semb.release()