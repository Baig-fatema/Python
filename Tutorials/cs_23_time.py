import datetime
import pytz as pt
t=datetime.time(12,45,6)
print(t)
d=datetime.date(2005,5,2)
print(d)
print("date time")
dt=datetime.datetime(2016,5,26,12,30,10)
print(dt)
tdelta=datetime.timedelta(hours=12)
print(dt+tdelta)

dt_today=datetime.datetime.today()
dt_now=datetime.datetime.now()
dt_utcnow=datetime.datetime.utcnow()
print(dt_now)
print(dt_today)
print(dt_utcnow)
print(dir(pt))

print("working the time zones using the pytz")
dt=datetime.datetime(2016,7,26,12,30,45,tzinfo=pt.UTC)
print(dt)

dt_now=datetime.datetime.now(tz=pt.UTC)
dt_utcnow=datetime.datetime.utcnow().replace(tzinfo=pt.UTC)
print(dt_now)
print(dt_utcnow)

dt_mtn=dt_utcnow.astimezone(pt.timezone('Indian/Mahe'))
print(dt_mtn)

# for tz in pt.all_timezones:
#     print(tz)
print(dt_mtn.isoformat())
print(dt_mtn.day)
# formate
print(dt_mtn.strftime('%B %d, %Y'))
dt_String='July 26, 2016'
dt_str=datetime.datetime.strptime(dt_String,'%B %d, %Y')
print(dt_str)