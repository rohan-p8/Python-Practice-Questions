class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

std1 = Student("Rohan")
std2 = Student("Amit")

std1.display()
std2.display()
