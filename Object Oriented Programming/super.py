
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

std1 = Student("Rohan", "Python")

print(std1.name)
print(std1.course)