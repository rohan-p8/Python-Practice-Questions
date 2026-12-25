try:
    no = [10,20,30]
    print(no[2])

except IndexError:
    print("Invalid index position")

else:
    print("Successfully get value from index: ", no)

finally:
    print("Finally block always executed whether exception occurrs or not in 'try' block")