import time
print("Time Module in python")

print(time.ctime())  #current time 
init=time.time()  #give the total seconds from 1st jan 1970 in float 
print(init)
#sleep
#time.sleep(4) #wait for 4 sec
print("After 4 seconds..")
#format the time
t=time.localtime()  #give the local time in seconds
print("Local time: ",t)

#strftime (formate the time)
ft=time.strftime("%y:%m:%d ",t)
print("current time: ",ft)
string_to_time=time.asctime(t)
print("String to time:",string_to_time)
def convert(datetime_str): 
    datetime_str = time.mktime(datetime_str) 
    format = "%b %d %Y %r"  
    dateTime = time.strftime(format, time.gmtime(datetime_str)) 
    return dateTime 
  
date_time = (2018, 12, 4, 10, 7, 00, 1, 48, 0) 
print(convert(date_time)) 
print(type(convert(date_time)))


