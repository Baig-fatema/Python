# import datetime
# import calendar

# balance=5000
# interest=130*.1
# monthly_pay=500

# today=datetime.date.today()
# days_in_currmon=calendar.monthrange(today.year,today.month)[1]

# print(days_in_currmon)

# days_untill_endofmonth=days_in_currmon-today.day

# print(days_untill_endofmonth)

# start_Date=today+datetime.timedelta(days=days_untill_endofmonth+1)

# print(start_Date)
# end_date=start_Date

# while balance>0:
#     interest_charge=(interest/12)*balance
#     balance+=interest_charge
#     balance-=monthly_pay

#     balance=round(balance,2)

#     if balance<0:
#         balance=0

#     #  balance=0 if balance<0 else round(balance,2)  
#     # 
#     print(end_date,balance)  
#     days_in_currmon=calendar.monthrange(end_date.year,end_date.month)[1]
#     end_date=end_date+datetime.timedelta(days=days_in_currmon)

import datetime

current_weight=220
goal_weight=180
avg_lbs_week=1.5

start_Date=datetime.date.today()

end_date=start_Date
while current_weight>goal_weight:
    end_date+=datetime.timedelta(days=7)
    current_weight-=avg_lbs_week

print(f"No of weeks {(end_date-start_Date).days//7}")
print(end_date)    

import math

print("Progress in every day")
goals_sub=100000
curr_sub=85000

sub_to_go=goals_sub-curr_sub

avg_subday=200

days_to_go=math.ceil((sub_to_go/avg_subday))
today=datetime.date.today()

print(today+datetime.timedelta(days=days_to_go))
