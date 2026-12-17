# Function annotations are used to provide hints about the types of arguments a function expects and the type of value it returns. They do not enforce type checking but can be useful for documentation and code readability.

def add(a: int, b: int) -> int:
    return a + b

print(add(10, 20))  # Output: 30