import sys
a = int(input("Enter A Number Of Element In Your List : "))
list = []
for i in range(a):
    a = int(input("Enter A Element :  "))
    list.append(a)
print(f"The Maximum Element In YOur List Is : {max(list)}")
print(f'The Minimum Element In Your List Is {min(list)}')    # find the element In Built function 

a = sys.maxsize
b = -sys.maxsize -1
print(a,b)
for i in list:
    if i>b:
        b=i
    elif i<a:
        a=i
print(a,b)

    