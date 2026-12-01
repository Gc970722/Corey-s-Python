# import my_module
# import my_module as mm
# from my_module import *
from my_module import find_index as F_I, test
import sys
import random
import math
import datetime
import calendar
import os



coures=['Maths', 'Physics', 'Chemistry', 'Social', 'History', 'Economics']

index = F_I(coures,'Social')
# print(index)

# print(help(sys))
# print(dir(sys))
# print(sys)


# print(sys.path)

print(random.choice(coures))

rads=math.radians(90)

print(math.sin(rads))


today=datetime.date.today()
print(today)


print(calendar.isleap(2020))

print(os.getcwd())

# to know the location of  import  

print(os.__file__)