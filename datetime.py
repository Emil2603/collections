import calendar
#printing the calendar of the year 2019
s = calendar.prcal(2020)

'''
import calendar;
cal = calendar.month(2020,3)
#printing the calendar of December 2018
print(cal)
'''


'''
from datetime import datetime as dt
'''
#Compares the time. If the time is in between 8AM and 4PM, then it prints w
#orking hours otherwise it prints fun hours
'''
if dt(dt.now().year,dt.now().month,dt.now().day,8)<dt.now()<dt(dt.now().year,dt.now().month,dt.now().day,16):
   print("Working hours....")
else:
   print("fun hours")
'''

'''
import datetime;
print(datetime.datetime.now())
'''

'''
import time;
for i in range(1,6):
    print(i)
    time.sleep(3)
'''

'''
import time;
print(time.asctime(time.localtime(time.time())))
'''
