# Method Overloading in Python: When we define multiple methods with the same name and different parameters in a class, it is known as method overloading. 
# Python does not support method overloading by default. However, we can achieve method overloading by using default arguments or variable-length arguments.

class A:

    def show(self):
        print("Welcome to class A")

    def show(self, name=''):
        print("Welcome to class A", name)

obj = A()
obj.show()

obj.show("Rohan")
