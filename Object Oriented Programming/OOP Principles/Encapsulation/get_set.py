
class Student:

    def __init__(self, marks):
        self.__marks = marks    # private variable

    def get_marks(self):        # getter method
        return self.__marks

    def set_marks(self, marks):

        if marks < 0 or marks > 100:
            print("Invalid marks. Please enter a value between 0 and 100.")
        else:
            self.__marks = marks  # setter method

std1 = Student(85)
print("Before modifying private variable:", std1.get_marks())  # Output: 85

std1.set_marks(95)  # Update marks to 95
print("After modifying private variable:", std1.get_marks())  # Output: 95