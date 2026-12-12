def calculate(a,b):
    add = a + b
    sub = a - b
    mul = a * b

    return add, sub, mul

result = calculate(10, 5)
print(type(result))
print(result)  # Output: (15, 5, 50)

# Function can return multiple values as a tuple. In the above example, the calculate function returns three values: add, sub, and mul. When we call the function and assign the result to the variable result, it will be a tuple containing the three values. We can access each value using indexing or unpacking.


add, sub, mul = calculate(10, 5)
print(f"Addition: {add}, Subtraction: {sub}, Multiplication: {mul}")

# In the above example, we are unpacking the tuple returned by the calculate function into three separate variables: add, sub, and mul. This allows us to access each value directly without using indexing.