days = int(input("Enter A Number Of Days : "))
day = 0
weak = 0;
year = 0;
if days>7 and days <365:
    weak = days//7
    day = days%7
elif days >=365:
    year = days//365
    day = days%365
    if day>7 :
        weak = day//7
        day = day%7

print(f"Your Days {days} is Converted in {year} Years {weak} Weaks and {day} Days")
