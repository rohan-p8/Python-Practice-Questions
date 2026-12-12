def show(city,name = "Rohan", age = 23):
    print(f"Hello {name}, you are {age} years old.")
    print(f"You are from {city}.")

show("kolhapur")
show("kolhapur", "Suhani", age=25)  # Keyword argument
show("kolhapur", "Suhani")  # Positional argument

# non-default args must be passed before default args. If we try to pass a non-default argument after a default argument, it will result in a syntax error.