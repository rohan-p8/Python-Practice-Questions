def calculate(a, b):
    add = a + b
    sub = a - b

    return add, sub  # Returning multiple values as a tuple

result = calculate(10, 5)

print(result)  # Output: (15, 5)
print(type(result))  # Output: <class 'tuple'>

a1, a2 = calculate(10, 5)  # Unpacking the returned tuple into two variables
print("Addition:", a1)
print("Subtraction:", a2)