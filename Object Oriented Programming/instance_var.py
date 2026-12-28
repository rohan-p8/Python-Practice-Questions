# Here, 'std1.name' and 'std2.name' are seperate instance variables

class Student:

    def __init__(self, name, age):
        self.name = name      # instance variable
        self.age = age

std1 = Student("Rohan", 23)
std2 = Student("Suhaniii", 22)

print(std1.name, std1.age)
print(std2.name, std2.age)