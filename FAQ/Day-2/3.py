# Find frequency of each character in a string

text = "banana"

frequency = {char: text.count(char) for char in text}

print(frequency)