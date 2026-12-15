import datetime

birth_day=int(input("enter your day(1-31):"))
birth_month=int(input("enter your birth month(1-12):"))
birth_year=int(input("enter your birth year(eg.2000):"))

today = datetime.date.today()
birth_date = datetime.date(birth_year,birth_month,birth_day)
age=today.year-birth_year 
if(today.month,today.day)<(birth_month,birth_day):
    age-=1
if(today.month,today.day)<(birth_month,birth_day):
    next_birth_year=today.year
else:
    next_birthday_year=today.year+1
next_birthday=datetime.date(next_birthday_year,birth_month,birth_day)
days_left=(next_birthday-today).days
print("your current age is :",age)
print("days left until your next birthday:",days_left)