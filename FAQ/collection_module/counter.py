from collections import Counter

text = "banana"

count = Counter(text)

print(count)

print(count.most_common(1))  # Most common character
print(count.most_common())  # Two most common characters

print(count['a'])  # Count of a specific character

print(count.keys())  # All unique characters

print(count.values())  # Count of all characters

print(count.update("b"))  # Update the count with new characters

print(count)  # Updated count after adding new characters

