# Method Overriding in Python: 



class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        super().sound()  # Call the parent class method
        print("Dog barks")

obj1 = Dog()

obj1.sound()
