try:
    value = int("abc")
    a = [10, 20, 20]
    print(a[5])

except (ValueError, IndexError):
    print("Invalid Conversion of str to int")