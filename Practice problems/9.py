# Create a function that accepts any number of positional arguments using *args and returns the largest number.

def largest(*args):

    max_num = args[0]

    for num in args:
        if num > max_num:
            max_num = num

    return max_num

result = largest(10,45,20,90,30)
print(result)
        