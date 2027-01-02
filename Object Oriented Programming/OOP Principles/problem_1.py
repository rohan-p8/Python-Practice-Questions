
class Student:

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course
    
    def display_details(self):
        print(f"Name : {self.name}\nAge : {self.age}\nCourse : {self.course}")

student1 = Student("Rohan", 23, "Python\n")
student2 = Student("Suhani", 23, "Java")

student1.display_details()
student2.display_details()