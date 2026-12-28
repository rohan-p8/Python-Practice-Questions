class Father:

    def skill(self):
        print("Gardening")

class Mother:

    def skill(self):
        print("Cooking")

class Child(Father, Mother):

    def c_skill(self):
        print("Coding")

c = Child()
c.skill()
c.c_skill()