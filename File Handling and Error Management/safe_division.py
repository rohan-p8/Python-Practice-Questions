def division(a, b):

    try:
        result = a / b

    except ZeroDivisionError:
        print("Division by zero error!!!")

    else:
        print(f"{a} / {b}: {result}")

    finally:
        print("Handled zero division error")

division(10, 2)
division(10, 0)