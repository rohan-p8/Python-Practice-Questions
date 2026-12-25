def division(a, b):

    try:
        result = a / b

    except ZeroDivisionError:
        return "Cannot divide by zero"

    else:
        return result

    finally:
        print("Division operation completed")

division(10, 2)
division(10, 0)