class Student:
    college = "DYP"        # class variable

    def __init__(self,name):
        self.name = name 

std1 = Student("Rohan")

print(std1.name)
print(std1.college)       # also access by 'obj.variable_name'
print(Student.college)    # prefer to access by 'class name'