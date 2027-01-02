# Polymorphism means same method behaves differently in different classes. It allows us to define methods in the child class with the same name as defined in their parent class. This is useful when we want to perform the same action in different ways for different objects.

# Polymorphism achieved through:
    # 1. Method Overriding
    # 2. Duck Typing
    # 3. Operator Overloading


# 1. Method Overriding

class Animal:

    def sound(self):
        print("Animal sound: ")

class Dog(Animal):

    def sound(self):
        super().sound()       # Call the parent class method
        print("Dog barks: Woof Woof")

dog = Dog()
dog.sound()  # Output: Dog barks: Woof Woof