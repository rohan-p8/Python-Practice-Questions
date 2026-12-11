def add_no(*args):
    total = 0
    print(type(args))
    for num in args:
        total += num
    return total

print(add_no(10,20,30))

print(add_no(10,2))