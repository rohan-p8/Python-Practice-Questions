class Person:
    def show_person(self):
        print("Person")

class Student(Person):
    def show_student(self):
        print("Student")

class Employee(Person):
    def show_employee(self):
        print("Employee")

class TeachingAssistant(Student, Employee):
    def show_ta(self):
        print("Teaching Assistant")

ta = TeachingAssistant()

ta.show_person()
ta.show_student()
ta.show_employee()
ta.show_ta()