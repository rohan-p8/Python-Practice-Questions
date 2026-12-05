# Method Overriding in Python: When a child class and a parent class have methods with the same name, it is known as method overriding. In this case, the method in the child class overrides the method in the parent class.


class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        super().sound()  # Call the parent class method
        print("Dog barks")

obj1 = Dog()

obj1.sound()
