from functools import reduce

no = [1,2,3,4,5]

total = reduce(lambda a, b: a + b, no)

print(total)