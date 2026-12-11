def stud(name, age):
    print("Name:", name)
    print("Age:", age)

stud(23, "Suhani")  # Positional arguments

# The code above runs because the arguments are passed in the order they are defined in the function. The first argument is assigned to 'name' and the second argument is assigned to 'age'.

# But it does not make sense to assign an integer to 'name' and a string to 'age'. This is where keyword arguments come into play.