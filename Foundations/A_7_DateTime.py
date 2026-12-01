import datetime
# rewatch

date=datetime.date(2026,11,26);
print('date \t:' , date)
today=datetime.date.today()

#+=========================================================

print(today.weekday())
print(today.isoweekday())

#==============================
tdelta=datetime.timedelta(days=7)

print(today +tdelta)

bday=datetime.date(2027,7,22)

tillBday=bday-today
print(tillBday)

#==============================================

dt=datetime.datetime(2026,11,26,18,52,35,100000)
print(dt)
# print(dt.year())
# print(dt.date())
# print(dt.time())

dt_today=datetime.datetime.today()
dt_now=datetime.datetime.now()
dt_utcnow=datetime.datetime.utcnow()

print(dt_today)
print(dt_now)
print(dt_utcnow)