def show(**details):

    for key, value in details.items():
        print(f"{key}: {value}")


show(name="Rohan", age=23, city="Pune", course="Python")

# The code above demonstrates the use of (**kwargs) keyword arguments in Python. The function `show` accepts any number of keyword arguments using the `**details` syntax, which collects them into a dictionary. Inside the function, we iterate over the dictionary items and print each key-value pair. When we call `show` with various keyword arguments, it prints out the details provided.