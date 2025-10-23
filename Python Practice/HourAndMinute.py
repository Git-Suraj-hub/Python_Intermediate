minutes = int(input("Enter A Minutes : "))
hour = 0
minut = minutes
if minutes>=60:
    hour = minutes//60
    minut = minutes%60
print(f"{minutes} minutes is Equal to {hour} hours {minut} Minutes")