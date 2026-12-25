# Catching exception object :
# try:
#     no = int("abc")

# except ValueError as error:
#     print(error)


try:
    no = int("abc")

except ValueError:
    print("Invalid conversion!! \nCheck data provided")