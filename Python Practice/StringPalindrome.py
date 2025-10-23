a = input("Enter Your String : ")
if a[0:] == a[::-1]:
    print(f"Given STring Is palindromer")
else:
    print(f"Given String Is Not A Palindrome Because \n {a[0:]} != {a[::-1]}")