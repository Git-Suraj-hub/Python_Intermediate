list = []
while True:
    try:
      a = int(input("Enter A Size Of List : "))
      if a<0:
          raise ValueError("Size Of List Is NOt Less Than 0 ")
      elif a==0:
          raise ValueError("Size Is Can't Be eQual Zero ")
      break
    except ValueError as e:
          print(f"{e}")
for i in range(a):
    while True:
        try:
            b = int(input("Enter a Element : "))
            list.append(b)
            break
        except ValueError as f:
            print(f"{f} : Please Enter Again Integer Value ")
addPositive = 0
addNegative = 0
add = 0
for i in list:
       add +=i
       if i>0:
           addPositive+=i
       else:
           addNegative+=i
print(list)
print(f"The Sum Of All  Integer in Your List is : {add}") 
print(f"The Sum Of All Positive Integer in Your List is : {addPositive}") 
print(f"The Sum Of All Negative Integer in Your List is : {addNegative}") 
        