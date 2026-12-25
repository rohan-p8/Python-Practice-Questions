try:

    with open("student.txt", "r", encoding="utf-8") as file:
        content = file.read()

        print(content)

except FileNotFoundError:
    print("student file does not exists")