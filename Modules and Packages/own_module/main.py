# import calculator
# import calculator as calc
# from calculator import add
from calculator import add, sub, mul
# from calculator import *

result = add(10, 20)


print(f"Addition : {result}")
print(f"Subtraction : {sub(40, 13)}")

print(f"Multiplication : {mul(5, 4)}")