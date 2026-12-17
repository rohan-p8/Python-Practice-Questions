# Nested Functions in Python
# A nested function is a function defined inside another function.
# Inner function can be used only inside the outer function and cannot be accessed from outside.

def outer():
    print("This is the outer function.")

    def inner():
        print("This is the inner function.")

    inner()  # Calling the inner function from within the outer function

outer()  # Calling the outer function
