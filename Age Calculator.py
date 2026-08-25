from datetime import datetime
year = int(input("Year: "))
month = int(input("Month: "))
day = int(input("Day: "))
today = datetime.now()
birthday = datetime(year,month,day)
age = today.year - birthday.year
if (today.month, today.day) < (birthday.month, birthday.day):
    age = age -1
print(f"Your age is {age}")