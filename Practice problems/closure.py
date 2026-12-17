# Closure in Python is a function object that has access to variables in its enclosing lexical scope, even after the outer function has finished executing. This allows the inner function to remember the state of the variables from the outer function.

def outer():
    numbers =[]

    def inner(x):
        numbers.append(x)
        print(numbers)

    return inner


closure_function = outer()  # This will return the inner function

closure_function(1)  # Output: [1]
closure_function(2)  # Output: [1, 2]
