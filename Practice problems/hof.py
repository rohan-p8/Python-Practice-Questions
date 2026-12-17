# Higher-order functions are functions that take other functions as arguments or return another functions as their results.

def square(num):
    return num * num

def cube(num):
    return num * num * num

def higher_order_function(num, operation):
    return operation(num)

num = 5

result = higher_order_function(num, square)
print(f"The square of {num} is: {result}")

result = higher_order_function(num, cube)
print(f"The cube of {num} is: {result}")