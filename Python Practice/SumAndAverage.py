list = [1,2,3,4,5,6,7,8,9,10]
sum = 0;
average = 0
for i in list:
    sum+=i
average = sum/list.__len__()
print(f"The TOtal Sum Of Your List Is {sum}\nThe Total Average Of Your List Is {average}")