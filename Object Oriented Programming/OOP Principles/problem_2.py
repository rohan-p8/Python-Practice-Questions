
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Developer(Employee):

    def __init__(self, name, salary, lang):
        super().__init__(name, salary)
        self.lang = lang

    def show_details(self):
        print(f"Name : {self.name}\nSalary : {self.salary}\nLanguage : {self.lang}")

dev = Developer("Rohan", 22000, "Python")
dev.show_details()
