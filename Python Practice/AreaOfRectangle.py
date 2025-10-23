while True:
    try:
        a = int(input("Enter a Length Of Rectangle : "))
        b = int(input("Enter A Width Of Rectangle : "))
        break    
    except ValueError as e:
        print(f'{e} : Your Input Is Not A Integer Please Enter Again integer Value ')
print(f"The Area Of Rectangle Is {a*b}")
