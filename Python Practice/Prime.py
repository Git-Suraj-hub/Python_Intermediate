a = int(input("Enter A Number : "))
b= int(a**0.5)
flag= 0
if a<2:
    print("given Number Is Not A Prime NUmber : ")
else:
    for i in range(2,b+1):
        if a%i==0:
            print("Given Number Is Not a prime Number : ")
            flag =1
            break
    if flag == 0:
        print("Given Number Is A Prime Number : ")