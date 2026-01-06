import time
from datetime import *
import datetime as dt
print("Date time module in python: ")
print(datetime.now())
print(datetime.today())
tday=dt.date.today()
print(tday.weekday())

tdelta=dt.timedelta(days=7)
print(tday-tdelta)
bday=dt.date(2005,5,2)
print("Birth day: ",bday)
tilltday=tday-bday
print("Myage: ",tilltday)
