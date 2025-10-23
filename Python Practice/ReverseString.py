text = "Hello"
print(text[-1])
print(text[:-1])
reversed_text = ""
for char in text:
    reversed_text = char + reversed_text  # Add each char at the beginning
print(reversed_text)