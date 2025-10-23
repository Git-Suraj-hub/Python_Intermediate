word = input("Enter a Words : ")
vowels = ['a','e','i','o','u','A','E','I','O','U']
w = [char for char in word if char in vowels ]
print(w)
print(w.__len__())