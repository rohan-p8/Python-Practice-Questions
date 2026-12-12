# Create a function that accepts any number of keyword arguments using **kwargs and prints each key-value pair.

def student_info(**kwargs):

    for key, value in kwargs.items():

        print(f"{key}: {value}")


student_info(name="Rohan", age=23, city="Pune", course="Python")
student_info(name="Suhani", age=23, city="Mumbai", course="Java")