class Father:

    def f_skill(self):
        print("Gardening")

class Mother:

    def m_skill(self):
        print("Painting")

class Child(Father, Mother):

    def c_skill(self):
        print("Coding")

child = Child()
child.f_skill()
child.m_skill()
child.c_skill()
