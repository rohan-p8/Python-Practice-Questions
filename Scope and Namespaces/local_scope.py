# local scope is created when a function is called. A variable created inside a function belongs to the local scope of that function, and can only be used inside that function.

def show():

    name = "local"   #local variable
    print(name)

show()
