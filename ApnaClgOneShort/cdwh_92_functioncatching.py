
#it is used when a function is used for the same value
#we used memoization technique in this
#the function maintain the cach here
#for example you call the function for value 2
#and the function return the 36 for val 2
#the this function will remeber that the output for value 2 is 36
#and store the 36 at cach
#so whenever you will call the same function for value 2 it
#will not waste time to calculate it will directly give you the stored result
#import functools
from functools import lru_cache
import time
print("Function caching in python: ")
@lru_cache #memoization
def fx(n):
    time.sleep(3)
    return n

print(fx(2))
print("done for 2")
print(fx(3))
print("done for 3")
print(fx(5))
print("done for 5")
#repeating so it will not sleep directly return the stored val
print(fx(2))
print("done for 2")
print(fx(3))
print("done for 3")
print(fx(5))
print("done for 5")
#waiting because val 80 is not known
print(fx(80))
print("done for 80")
#the cache will be earsed oncle you close the prog or file

