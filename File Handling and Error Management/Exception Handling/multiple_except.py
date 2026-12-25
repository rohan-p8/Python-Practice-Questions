try:
    no = [10, 20, 30]
    print(no[5])

except IndexError:
    print("Invalid index position")

except ValueError:
    print("Invalid value")

except Exception:
    print("Some other errors occurred")

