# Function as a variable

def greet():
    print("Hello")

msg = greet
msg()

# From above example, we can see that the function greet is assigned to the variable msg. When we call msg(), it will execute the greet function and print "Hello". This demonstrates that functions can be treated as variables in Python, allowing us to assign them to other variables and call them using those variables.