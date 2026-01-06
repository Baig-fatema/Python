print("Differnce between the str and the repr")

a=[1,2,3,4,5]
b="Sample String"
print("Str")
print (str(a))
print(str(b))
print("Repr")
print(repr(a))
print(repr(b))

import datetime
import pytz

a=datetime.datetime.utcnow().replace(tzinfo=pytz.UTC)
b=str(a)

print(f'str(A) : {str(a)}')
print(f'str(b) : {str(b)}')

print()

print(f'repr(A): {repr(a)}')
print(f'repr(B): {repr(b)}')