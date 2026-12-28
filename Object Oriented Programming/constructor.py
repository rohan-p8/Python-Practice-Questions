class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name)
        print(self.age)


s1 = Student("Rohan", 23)
s2 = Student("Suhani", 24)

s1.display()
s2.display()