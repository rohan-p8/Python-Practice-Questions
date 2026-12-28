class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

class Cat(Dog):
    def meow(self):
        print("Meowww")

cat = Cat()
cat.eat()
cat.bark()
cat.meow()