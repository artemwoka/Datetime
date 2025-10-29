import calendar  
cal = calendar.TextCalendar()

year = int(input())
month = int(input())

print(calendar.TextCalendar().formatmonth(year, month))