with open("write.txt", "w", encoding="utf-8") as file:

    file.write("Hello Suhaniii ! How are youuu ? \nWhat are you doing tomorrow")

with open("write.txt", "rt", encoding="utf-8") as file:
    content = file.read()

print(content)