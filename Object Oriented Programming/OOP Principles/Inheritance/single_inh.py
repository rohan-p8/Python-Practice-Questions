class Hospital:

    def details(self):
        print("Hospital details ...")

class Person1(Hospital):

    def person_details(self):
        print("Person1 details ...")

p1 = Person1()
p1.details()
p1.person_details()
