import string
word = input("Enter a Words : ")
print(word)
if set(string.ascii_lowercase) <= set(word.lower()):
    print("Given Sentence Is Pangram ")
else:
    print("Given Sentence is not a pangram ")