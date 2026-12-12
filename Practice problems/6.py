def addition(*args):
    total = 0

    for num in args:
        total += num

    return total

result = addition(1, 2, 3, 4, 5)
print(result)  # Output: 15

# In the above example, the addition function takes a variable number of arguments using the *args syntax. It calculates the sum of all the numbers passed as arguments and returns the total. When we call the function with multiple arguments, it adds them up and returns the result.