# Number of days per month. first val is plcaeholder for index purpose.print
month_days=[0,31,28,31,30,31,30,31,31,30,31,30,31];


def is_leap(year):
  """Return True for leap year, False for non-leap years."""
  return year % 4 == 0 and ( year % 100 != 0 or year % 400 ==0 )

def days_in_month(y,m):
  """Return no.of days in that month in that year."""

  if not 1<= m <=12:
    return 'Invalid Month';

  if m == 2 and is_leap(y):
    return(29)

  return  month_days[m]


print(is_leap(2020))

print(days_in_month(2020,2))

