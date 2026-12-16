# 'global' keyword is used to modify the global variable inside a function

count = 0

def increment():

    global count

    count += 1
    print(count)

increment()
increment()

print(count)